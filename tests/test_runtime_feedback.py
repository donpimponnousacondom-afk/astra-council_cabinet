import asyncio
import json
import time

import pytest

from support.provider import install_client
from support.runtime import completion, settle
from support.runtime_feedback import enable_documents, ready, reply, responses, runtime_facts, tool


@pytest.mark.parametrize("name", ["council_silence"])
async def test_empty_terminal_call_returns_usage_then_allows_repaired_final_decision(kernel, name):
    _, transport = ready(kernel)
    requests = []

    async def handle(request):
        requests.append(json.loads(request.content))
        if len(requests) == 1:
            return reply(tool(name, {}))
        report = responses(requests[-1])[-1]
        assert report["usage_only"] is True
        assert report["executed"] is False
        assert report["usage"]["tool"] == name
        return completion("Ready now")

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert len(requests) == 2
    assert kernel.store.one("SELECT status FROM turns")["status"] == "sent"
    transport.send.assert_awaited_once()
    assert transport.send.await_args.args[2] == "Ready now"


@pytest.mark.parametrize(
    "arguments,paths",
    [
        (
            {"content": 17, "reply_to": "unknown", "artifact_ids": ["missing", 4]},
            {"$", "$.reply_to", "$.artifact_ids[0]", "$.artifact_ids[1]"},
        ),
        (
            {
                "content": "<think>private</think>",
                "reply_to": "unknown",
                "artifact_ids": ["missing", "also-missing"],
            },
            {"$", "$.reply_to", "$.artifact_ids[0]", "$.artifact_ids[1]"},
        ),
    ],
)
async def test_attachment_schema_and_semantic_failures_are_aggregated_without_dispatch(
    kernel, arguments, paths
):
    _, transport = ready(kernel)
    requests = []

    async def handle(request):
        body = json.loads(request.content)
        requests.append(body)
        if len(requests) == 1:
            # Seed an owned artifact; next request discovers attachment preparation.
            from hortator.plugins import ToolContext

            bot = kernel.store.get("bots", "ada")
            turn = kernel.store.one("SELECT id FROM turns")["id"]
            kernel.registry.artifact(
                b"fixture", "text/plain", ".txt", ToolContext(bot, "222222222222222222", turn)
            )
            return reply(tool("council_silence", {}))
        if len(requests) == 2:
            assert "discord_attach" in [t["function"]["name"] for t in body["tools"]]
            return reply(tool("discord_attach", arguments))
        report = responses(body)[-1]
        assert {error["path"] for error in report["errors"]} == paths
        assert report["error_count"] == 4
        assert report["executed"] is False
        assert {"files", "artifact_ids", "message"} <= report["usage"]["parameters"]["properties"].keys()
        return reply(tool("council_silence", {"label": "Repaired"}))

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert len(requests) == 3
    assert kernel.store.one("SELECT status FROM turns")["status"] == "silent"
    transport.send.assert_not_awaited()
    assert not kernel.store.rows("SELECT * FROM outbox")


@pytest.mark.parametrize("terminal_first", [False, True])
async def test_mixed_terminal_and_mutating_tool_batch_executes_neither(kernel, terminal_first):
    _, transport = ready(kernel, enabled_plugins=["memory"])
    requests = []

    async def handle(request):
        body = json.loads(request.content)
        requests.append(body)
        if len(requests) == 1:
            calls = [
                tool("memory", {"operation": "write", "key": "bad", "value": "Must not be saved"}, "write"),
                tool("council_silence", {"label": "Listen"}, "silent"),
            ]
            return reply(*(list(reversed(calls)) if terminal_first else calls))
        reports = responses(body)
        assert len(reports) == 2
        assert all(report["executed"] is False and "only tool call" in report["error"] for report in reports)
        assert all("usage" in report for report in reports)
        return reply(tool("council_silence", {"label": "Understood"}))

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert kernel.store.one("SELECT status FROM turns")["status"] == "silent"
    assert not kernel.store.rows("SELECT * FROM memories")
    transport.send.assert_not_awaited()


@pytest.mark.parametrize("name,raw", [("council_silence", '{"label":'), ("memory", '{"operation":')])
async def test_malformed_terminal_or_plugin_call_delivers_full_usage_to_next_request(kernel, name, raw):
    ready(kernel, enabled_plugins=["memory"])
    count = 0

    async def handle(request):
        nonlocal count
        count += 1
        if count == 1:
            return reply(tool(name, raw))
        report = responses(json.loads(request.content))[-1]
        assert report["errors"][0]["rule"] == "json"
        assert report["usage"]["tool"] == name
        assert report["usage"]["parameters"]["required"]
        return reply(tool("council_silence", {"label": "Done"}))

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert count == 2
    assert kernel.store.one("SELECT status FROM turns")["status"] == "silent"


async def test_repeated_terminal_help_stops_at_existing_round_budget(kernel):
    _, transport = ready(kernel, max_tool_rounds=2)
    requests = []

    async def handle(request):
        requests.append(json.loads(request.content))
        return reply(tool("council_silence", {}))

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert len(requests) == 3
    turn = kernel.store.one("SELECT status,error FROM turns")
    assert turn["status"] == "failed" and "budget exhausted" in turn["error"]
    transport.send.assert_not_awaited()


@pytest.mark.parametrize("denied", ["council_inspect", "does_not_exist"])
async def test_mixed_batch_does_not_disclose_usage_for_ungranted_or_unknown_tools(kernel, denied):
    _, transport = ready(kernel)
    requests = []

    async def handle(request):
        body = json.loads(request.content)
        requests.append(body)
        if len(requests) == 1:
            return reply(tool("council_silence", {"label": 12}, "terminal"), tool(denied, {}, "denied"))
        reports = responses(body)
        assert reports[0]["usage"]["tool"] == "council_silence"
        assert reports[0]["error_count"] == 2  # Batch error and invalid content type together.
        assert "usage" not in reports[1]
        assert "not enabled" in reports[1]["error"]
        assert reports[1]["executed"] is False
        return reply(tool("council_silence", {"label": "Understood"}))

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert kernel.store.one("SELECT status FROM turns")["status"] == "silent"
    transport.send.assert_not_awaited()


async def test_rejected_batch_shares_only_identical_usage_and_preserves_every_receipt(kernel):
    ready(kernel, enabled_plugins=["filesystem"], max_tool_rounds=5, max_calls_per_round=10)
    plugin = kernel.store.get("plugins", "filesystem")
    kernel.store.put("plugins", {**plugin, "enabled": True})
    calls = [
        tool(
            "filesystem",
            {"operation": "read", "path": f"{i}.txt", "length" if i < 9 else "limit_bytes": 18000},
            f"read-{i}",
        )
        for i in range(11)
    ]
    calls.append(tool("filesystem", {"operation": "write", "path": "skip.txt", "content": "skip"}, "write"))
    requests = []

    async def handle(request):
        requests.append(json.loads(request.content))
        if len(requests) <= 3:
            return reply(tool("filesystem", {"operation": "status"}, f"status-{len(requests)}"))
        if len(requests) == 4:
            return reply(*calls)
        return completion(silence=True)

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert kernel.store.one("SELECT status FROM turns")["status"] == "silent"
    assert len(requests) == 5
    facts = runtime_facts(requests[0])
    assert facts["max_calls_per_round"] == 10 and facts["calls_executed_if_over_limit"] == 0
    assert "task_start" not in facts
    messages = [m for m in requests[-1]["messages"] if m["role"] == "tool"]
    assert [m["tool_call_id"] for m in messages] == ["status-1", "status-2", "status-3"] + [
        call["id"] for call in calls
    ]
    reports = responses(requests[-1])[3:]
    assert [r["usage"]["example"]["operation"] for r in reports if "usage" in r] == ["read", "write"]
    assert len({r["result_id"] for r in reports}) == 12
    for i, report in enumerate(reports):
        assert report["executed"] is False
        assert report["errors"][0]["rule"] == "batch" and "maximum 10" in report["error"]
        assert [e["path"] for e in report["errors"][1:]] == (["$.length"] if i < 9 else [])
        row = kernel.store.one("SELECT content FROM tool_result_evidence WHERE id=?", (report["result_id"],))
        original = json.loads(row["content"])
        if 0 < i < 11:
            assert report["usage_from_result_id"] == reports[0]["result_id"]
            assert original["usage"] == reports[0]["usage"]
        assert original["errors"] == report["errors"]
    assert len(kernel.store.rows("SELECT seq FROM events WHERE kind='tool.failed'")) == 12


@pytest.mark.parametrize("extension,remaining,calls", [(20, 20, 8), (2, 9, 8), (0, 9, 4)])
async def test_task_preview_matches_actual_next_round_without_adding_budgets(
    kernel, extension, remaining, calls
):
    ready(
        kernel,
        enabled_plugins=["document_site", "web_fetch"],
        max_tool_rounds=10,
        max_calls_per_round=4,
        document_task_rounds=extension,
        document_task_calls_per_round=8,
        work_task_rounds=12,
        work_task_calls_per_round=6,
    )
    enable_documents(kernel)
    requests = []

    async def handle(request):
        requests.append(json.loads(request.content))
        if len(requests) == 1:
            return reply(tool("document_site", {"operation": "create", "site": "report"}))
        return completion(silence=True)

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    before, after = map(runtime_facts, requests)
    assert before["rounds_remaining"] == 10 and before["max_calls_per_round"] == 4
    preview = before["task_start"]["next_round_if_confirmed_and_work_continues"]
    assert set(preview) == {"document_site", "web_fetch"}
    assert preview["web_fetch"] == {"operations": ["start"], "rounds_remaining": 12, "calls_per_round": 6}
    assert preview["document_site"]["operations"] == ["create", "start", "edit"]
    assert preview["document_site"]["rounds_remaining"] == after["rounds_remaining"] == remaining
    assert preview["document_site"]["calls_per_round"] == after["max_calls_per_round"] == calls
    assert "task_start" not in after
    assert after["task_budget"]["plugin"] == "document_site"
    assert after["task_budget"]["renewable_this_turn"] is False
    assert after["task_budget"]["active"] is bool(extension)


async def test_autonomous_document_start_unlocks_extended_rounds_and_call_batch_for_council_bot(kernel):
    ready(
        kernel,
        enabled_plugins=["document_site"],
        max_tool_rounds=1,
        max_calls_per_round=1,
        document_task_rounds=2,
        document_task_calls_per_round=2,
    )
    enable_documents(kernel)
    # A council peer, not The Boss, supplied the message. Plugin availability is the authorization.
    kernel.store.execute("UPDATE messages SET author_id='777777777777777777'")
    requests = []

    async def handle(request):
        body = json.loads(request.content)
        requests.append(body)
        index = len(requests)
        if index == 1:
            return reply(tool("document_site", {"operation": "create", "site": "summary"}))
        if index == 2:
            budget = responses(body)[-1]["task_budget"]
            assert budget["active"] is True and budget["rounds_remaining"] == 2
            assert budget["calls_per_round"] == 2
            return reply(
                tool(
                    "document_site",
                    {
                        "operation": "write",
                        "site": "summary",
                        "path": "index.html",
                        "content": "<h1>Summary</h1>",
                    },
                    "html",
                ),
                tool(
                    "document_site",
                    {
                        "operation": "write",
                        "site": "summary",
                        "path": "style.css",
                        "content": "body { color: green; }",
                    },
                    "css",
                ),
            )
        if index == 3:
            return reply(tool("document_site", {"operation": "publish", "site": "summary"}))
        assert {item["function"]["name"] for item in body["tools"]} == {"council_silence"}
        assert "max_calls_per_round" not in runtime_facts(body) and "task_start" not in runtime_facts(body)
        report = responses(body)[-1]
        assert report["local_ready"] is True
        assert report["remote_status"] == "disabled"
        return reply(tool("council_silence", {"label": "Local document ready"}))

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert len(requests) == 4
    assert kernel.store.one("SELECT status FROM turns")["status"] == "silent"
    assert kernel.registry.documents.read_file("ada", "summary", "index.html")[0] == b"<h1>Summary</h1>"
    assert (
        kernel.store.one("SELECT status FROM document_sync_queue ORDER BY revision DESC")["status"]
        == "queued"
    )


async def test_restarting_document_tasks_does_not_renew_extra_rounds_or_time(kernel):
    ready(kernel, enabled_plugins=["document_site"], max_tool_rounds=1, document_task_rounds=2)
    enable_documents(kernel)
    requests, budgets = [], []

    async def handle(request):
        body = json.loads(request.content)
        requests.append(body)
        if len(requests) > 1:
            budgets.append(responses(body)[-1]["task_budget"])
        return reply(tool("document_site", {"operation": "create", "site": f"summary-{len(requests)}"}))

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert len(requests) == 4
    assert [budget["rounds_remaining"] for budget in budgets] == [2, 1, 0]
    assert all(budget["renewable_this_turn"] is False for budget in budgets)
    assert (
        budgets[0]["seconds_remaining"] >= budgets[1]["seconds_remaining"] >= budgets[2]["seconds_remaining"]
    )
    assert len(kernel.store.rows("SELECT * FROM document_sites")) == 3
    assert len(kernel.store.rows("SELECT * FROM events WHERE kind='tool.task_started'")) == 1
    assert kernel.store.one("SELECT status FROM turns")["status"] == "failed"


async def test_zero_extra_rounds_preserves_normal_budget(kernel):
    ready(kernel, enabled_plugins=["document_site"], max_tool_rounds=1, document_task_rounds=0)
    enable_documents(kernel)
    requests = []

    async def handle(request):
        body = json.loads(request.content)
        requests.append(body)
        if len(requests) == 1:
            return reply(tool("document_site", {"operation": "create", "site": "summary"}))
        assert responses(body)[-1]["task_budget"]["active"] is False
        assert {item["function"]["name"] for item in body["tools"]} == {"council_silence"}
        return reply(tool("council_silence", {"label": "Normal budget"}))

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    assert len(requests) == 2
    assert kernel.store.one("SELECT status FROM turns")["status"] == "silent"


async def test_document_deadline_cancels_generation_and_preserves_local_draft(kernel):
    # Short internal fixture deadline exercises cancellation without a 30-second production minimum wait.
    _, transport = ready(kernel, enabled_plugins=["document_site"], document_task_seconds=0.1)
    enable_documents(kernel)
    count = 0

    async def handle(request):
        nonlocal count
        count += 1
        if count == 1:
            return reply(tool("document_site", {"operation": "create", "site": "summary"}))
        await asyncio.sleep(0.5)
        return completion("Too late")

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    turn = kernel.store.one("SELECT status,error FROM turns")
    assert turn["status"] == "failed" and "time budget exhausted" in turn["error"]
    assert kernel.store.one("SELECT status FROM requests ORDER BY started_at DESC")["status"] == "cancelled"
    assert kernel.store.one("SELECT slug FROM document_sites")["slug"] == "summary"
    transport.send.assert_not_awaited()


@pytest.mark.parametrize("cooldown", [False, True])
async def test_deadline_blocks_expired_cooldown_dispatch_but_does_not_cancel_accepted_send(kernel, cooldown):
    bot, transport = ready(kernel, enabled_plugins=["document_site"], document_task_seconds=0.1)
    enable_documents(kernel)
    count = 0
    if cooldown:
        kernel.store.execute("UPDATE bot_runtime SET last_sent=? WHERE bot_id=?", (time.time(), bot["id"]))
    else:

        async def send(*args, **kwargs):
            await asyncio.sleep(0.2)
            return "888888888888888888"

        transport.send.side_effect = send

    async def handle(request):
        nonlocal count
        count += 1
        if count == 1:
            return reply(tool("document_site", {"operation": "create", "site": "summary"}))
        return completion("Local draft created")

    await install_client(kernel, handle)
    await kernel.engine.tick()
    await settle(kernel)
    turn = kernel.store.one("SELECT status,error FROM turns")
    if cooldown:
        assert turn["status"] == "failed" and "before Discord dispatch" in turn["error"]
        transport.send.assert_not_awaited()
        assert kernel.store.one("SELECT status FROM outbox")["status"] == "failed"
    else:
        assert turn["status"] == "sent"
        transport.send.assert_awaited_once()
        assert kernel.store.one("SELECT status FROM outbox")["status"] == "sent"
