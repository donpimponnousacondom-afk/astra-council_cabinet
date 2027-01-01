# Private files, isolated Bash and complete web reading

Bots can import an observed attachment, inspect its measured size/dimensions, compress a separate copy with real local tools and attach the resulting owned artifact through their normal response. They can also traverse and search complete fetched text snapshots, keep working files and use a bounded extended task. Existing bot identities, allowed channels, owner authorization, provider budgets and uncertain-send handling continue to apply.

## Enablement

For one directory per bot without task selection, use the separate optional
[Simple filesystem](FILESYSTEM.md). Its files are automatically mounted by Bash
while enabled. The task-based setup below remains available independently.

1. In **Plugins**, enable **Private workspaces** (`workspace`) for file operations. Enable **Isolated Bash** (`shell`) when execution is wanted. Both are disabled in a newly seeded configuration and require no API key. Existing installations receive these disabled entries without changing any bot grant or provider configuration.
2. In **Bots → Edit → Capabilities**, grant the desired tools to each bot. Bash alone supports disposable commands; persistent task runs additionally require the workspace grant. **Web fetch** retains its existing ID/global setting and URL-only behavior; grant it for durable reading. Hortator still accepts only the genuine human owner `1482143139828596916`.
3. Inspect **Files, web reading and jobs** for actual runner readiness and selected utilities. A non-root Linux account, a compatible Bubblewrap, unprivileged namespaces, pidfds, libseccomp, Bash and the installed Python 3.14/Pillow/pip, uv, micromamba and documented utilities are needed. Readiness executes a real isolated probe. The runner fails closed when these requirements are unavailable. See [operator setup and execution boundary](SHELL_RUNNER.md).
4. Adjust the visible global working limits and per-bot **Extended file and reading tasks** fields. Advanced per-bot plugin JSON overrides the global configuration under the same validation. Provider keys, Discord credentials and document publication settings are independent.

Model commands may install Python/native packages into task-lived sandbox scratch;
they cannot install host packages or change host policy. All storage modes receive
one common environment description: use `uv pip install PACKAGE` or
`pip install PACKAGE` in the active `/packages/venv`, and `pkg install PACKAGE`
for conda-forge native tools whose commands enter PATH. `/tmp` aliases
`/packages/tmp`; both share the shell package budget and task lifetime. Persistent
`pip --target /workspace/pylibs` installs are an optional technique for suitable
packages that fit the saved filesystem limits. See [shell details](SHELL_RUNNER.md).
Installing/enabling the feature in another checkout requires the ordinary
integration, committed build and shared-Screen rollout procedure; the parallel
implementation branch itself is not a deployment.

## Model workflow

For one-off commands, call `shell` with `{"operation":"run","command":"python3 -c \"print(1 + 1)\""}` and omit `task`. This needs only shell, starts with an empty disposable `/workspace` when Simple filesystem is not mounted, and keeps job logs. Task scratch is separate from that workspace. To retain `/workspace` files between calls and completed tasks, use Simple filesystem or the task workflow below. See [storage modes and limits](SHELL_RUNNER.md#disposable-commands-and-persistent-tasks).

Each available tool accepts `{}` for full usage without executing its handler. Invalid calls return all detectable argument errors and complete usage. Arguments are named JSON fields. See the permanent [tool contract](TOOLS.md).

```json
{"operation":"start","task":"compress-image"}
{"operation":"import_attachment","task":"compress-image","path":"original.png","message_id":"555555555555555555","attachment_id":"987654321"}
{"operation":"stat","task":"compress-image","path":"original.png"}
```

The three calls above use `workspace`. IDs must come from messages already observed in the authorized channel. Original image bytes up to **20 MiB** remain intact; cached pixels are reused. Expired signed URLs produce an accurate recovery message. A refreshed authenticated observation or a new upload can recover the source. Local transforms preserve the imported original and write another path.

Use `shell` for a real command, for example:

```json
{"operation":"run","task":"compress-image","command":"python3.14 -c \"from PIL import Image; im=Image.open('original.png'); print(im.size); im.convert('RGB').save('compressed.jpg',quality=60,optimize=True)\""}
```

Then send the saved output directly through `discord_attach`:

```json
{"files":[{"source":"workspace","task":"compress-image","path":"compressed.jpg"}],"message":"Compressed image attached."}
```

This sends the file and optional message and finishes the reply; no export or
later assistant answer is needed. The attachment ceiling remains independently
**8,000,000 bytes**. Explicit `workspace.export` remains optional for actions
that consume an artifact ID; it queues no publication and sends no Discord
message itself. Cross-turn artifact references remain forbidden; a later turn
can attach the authorized saved path again. See [direct file replies](TOOLS.md#direct-file-replies).

For long reading, call `web_fetch` with `{"operation":"start"}`, then `{"url":"https://example.com/document"}`. Follow its exact `next` arguments to traverse the saved snapshot, or use `search` for stable excerpts and offsets. Download bytes remain capped at **1,000,000** by default and as an operator ceiling; pagination does not redownload or raise that limit. Python Unicode character offsets are distinct from file/log byte offsets and model tokens. [Web reading contract](WEB_READING.md)

## Task and active-context budgets

| Per-bot field | Default | Meaning |
| --- | --- | --- |
| `work_task_rounds` | 20 | Additional work rounds after the first successful workspace/web start; zero disables this extension |
| `work_task_calls_per_round` | 8 | Calls allowed in each subsequent extended round, executed sequentially |
| `work_task_seconds` | 900 | Elapsed extended work deadline, bounded to 30–7,200 seconds |
| `tool_working_set_chars` | 120,000 | Maximum serialized Unicode characters in active tool exchanges; configurable from 12,000 to 1,000,000 |

The existing `document_task_*` defaults and successful document-start behavior are retained. Only the **first runtime-confirmed task start** of any of these packs can extend a turn. Repeated starts, changing task IDs, starting shell jobs or switching between document/workspace/web tools cannot stack rounds or reset the clock. Zero additional rounds on that first start also prevents another pack from opening a later extension. Normal final-response opportunities, cancellation, provider concurrency, hourly activation and measured daily-cost checks remain in force. Exhausting the time deadline stops work and retains previously saved files; it does not promise a late Discord send.

The runtime facts preview the next budget **if the engine confirms a task
start and tool work continues**. Available starters are `document_site` create/start/edit,
`workspace` start and `web_fetch` start. The current call limit still applies to
the whole initiating batch. The next remaining round count is the greater of
the ordinary remainder after consuming this round and the configured task
rounds. For example, with 10 rounds left and a 20-round task, a confirmed
start leaves 20. A positive task setting also selects its own call cap even
when the ordinary remainder is larger. Zero keeps the current cap. After the
first confirmed start, the live `task_budget` replaces the preview.

Use the latest runtime facts to plan each round. A successful tool operation
alone does not guarantee a budget change. A large document manifest may be
paged before the engine sees its start marker. A background handoff can also
close tool work even when a start was confirmed.

Tool-result pages use character counts, independent of the generation model's
tokenizer. The inline ceiling is **30,000 serialized Unicode characters per
result**. Larger replies are saved completely before returning a readable preview
of up to **6,000 source characters**, shortened further when JSON escaping or
metadata requires it. `result_is_paged`, `range`, `total_chars`, `has_more`,
`next_tool` and `next` identify exactly what was shown and how to continue.
Native fetched-text pages keep document offsets; evidence pages keep offsets in
the original saved JSON. Repeated paging never nests wrappers or repeats the
original action. The registry's former generic 50,000-character destructive
fallback is removed for all plugins.

The active exchange budget is separate from the per-result ceiling. Older large
bodies may become explicit references, then complete old call/result pairs may
leave the active prompt. Fresh results are shortened into readable pages when a
batch does not fit; one large result does not automatically hide its siblings.
If even the batch's native assistant payload and minimum protocol metadata cannot
fit, the complete pair may be omitted with bounded recovery/job receipts.
Retained assistant continuation fields/signatures remain unchanged. No helper
model or unmetered summary request is used.

The existing calibrated whole-prompt context check remains separate. It accounts
for conversation, schemas, summary, response reserve and tool exchanges; it can
require shorter character pages when actual prompt headroom is low. It is not
the old fixed 6,000-token tool allowance. Legacy `tool_working_set_tokens` fields
are accepted on old API/snapshot input but ignored and removed on normal saves.
Existing records without the new field use 120,000 characters; deployment does
not rewrite their configuration or change rounds, grants or provider settings.

Successful search results first page duplicated raw HTTP previews/headers when
the tool working set exceeds its budget, preserving extracted entries and their
source URLs. Within a call/result group, large bodies are replaced individually
and minimization stops as soon as the remaining group fits; one oversized result
must not automatically hide its smaller siblings. No budget or saved evidence
is changed by this projection.

References explicitly state that omitted text is **not in the active prompt and has not been summarized**. They retain bounded recent progress, file/document/job handles and a unique `result_id`. Save durable notes through granted workspace or memory operations. To reread an original result, any granted workspace/web-fetch/shell pack supports `{"operation":"read_result","result_id":"result_…","offset":0,"length":2000}`. Its offsets count Unicode characters in the original serialized JSON. Fetch/file/job handles can instead reread their native content.

Each omitted-result reference names **`reread_tool`** and provides its complete
**`reread`** arguments, using numeric offsets and lengths. The reader is selected
from tools advertised in that round, preferring the original tool when it supports
evidence reads. Otherwise an available web-fetch, workspace, shell, web-search,
Dumb Search or council-inspection reader is named explicitly. These operations
read saved local evidence; using `web_fetch` here does not fetch a website.
Channel and global memory now also advertise native `read_result`, so their
own omitted replies can be paged without a web/workspace grant. The same original
scope and transitive source-grant checks apply through every reader; a reference
does not grant another tool's capability. [Memory paging](GLOBAL_MEMORY.md)
preserves oversized replies before limiting their model-facing pages. When a bot
has callable tools but none of these native readers, the harness advertises
`tool_result_read(result_id, offset, length)` as a fallback. This is a reserved
read-only runtime tool, not a dashboard plugin or an extra capability grant. It
rechecks the original tool and transitive grants and enforces the same bot,
channel and turn boundary. It consumes ordinary tool-call/round budgets.
An exhausted tool budget or absent reader yields `reread_unavailable`, with no
invented paging call. Carried references are refreshed for the next round's
available tools. Paging continuations retain the source and offset, and a complete
read requires reaching the reported end; a partial page is not full verification.
When a reader is unavailable, `next: null` with `reread_unavailable` and
`has_more: true` means unread text remains, not end of evidence.

When an omitted result was itself a `read_result` page, its recovery arguments
point to `source_result_id` at the original `range.start`, not at the new page's
evidence wrapper. The page's receipt remains available as `page_result_id`.
Repeated recovery therefore returns the same source range without nesting JSON
wrappers. Council inspection preserves its native `resource: "read_result"`
arguments; all existing scope and transitive-grant checks still apply.

Complete redacted tool results are immutable in SQLite `tool_result_evidence`, alongside the original event and request trajectory. Final start-result evidence includes the budget metadata actually presented to the model. Reused provider call IDs receive distinct result IDs. Evidence reads enforce the original bot, channel and turn, and recheck all original source grants, including through chains of reread pages. Previously sent provider-request evidence is never rewritten. Evidence shares the existing trajectory retention; it does not expire when a fetched snapshot or job log expires.

## Inspection, storage and retention

Authenticated **Files, web reading and jobs** panels show bounded recent records, runner readiness, owned files, image/binary metadata, paged text and job output. Text appears as escaped source data, never executable HTML. Read-only inspection does not run model commands, publish a site or extend expiry. The dashboard remains the owner's administrative view; workspace APIs stay scoped. Granted shell networking shares host reachability, including local HTTP services; it supplies no dashboard credentials.

| Store | Location under external `HORTATOR_DATA_DIR` | Policy |
| --- | --- | --- |
| Simple filesystem | `filesystems/` + SQLite bot/generation/import metadata | One directory per bot; see [FILESYSTEM.md](FILESYSTEM.md) for limits and mount behavior |
| Workspaces | `workspaces/` + SQLite scope/import/turn metadata | Default 128 MiB/task, 512 MiB/bot, 32 tasks/bot, 1,000 entries/task; 30-day inactivity expiry, protected active references |
| Jobs | `jobs/` | Default 1 MiB combined output/job, 100 MiB output/bot, 200 recent job records/bot; oldest eligible completed metadata is automatically archived under `jobs/archive/` without consuming slots; recent/archived inactive logs expire after 7 days |
| Fetched text | `fetched_documents/` + SQLite snapshot/reference metadata | Default 50 MB/bot, 7-day fixed snapshot expiry, at most 1,000 ready snapshots and bounded expired metadata |
| Tool evidence | `council.sqlite3` | Immutable redacted trajectory evidence, with source permission dependencies |

Expiry cleanup happens on new work admission and protects active jobs/running-turn references; it never treats another store's files as disposable workspace scratch. Quota reductions do not delete history; a lower recent-job limit can archive additional inactive records on the next admission. Missing or expired snapshots have explicit errors and a separate refetch operation. Job restart recovery marks unfinished jobs interrupted and never replays commands. Monitor retained trajectory/storage; automatic shell metadata archival preserves active references. Manual storage maintenance still requires stopping the runtime and checking references. [Workspace details](WORKSPACES.md), [job limits and resource scope](SHELL_RUNNER.md)

Backups/restores must include **filesystems, workspaces, jobs and fetched_documents**, in addition to the existing database, matching key, artifacts, images and sites. The CLI includes these directories. Stop the runtime for a complete consistent archive; copying only SQLite cannot restore owned file bytes or logs. Restore into an empty external directory with 0700 directories/0600 files. [Backup procedure](OPERATIONS.md#backup-and-restore)

The shell has hard per-process address-space/process/file/output/time limits and finite tmpfs byte mounts. File counts are monitored during execution and strictly checked before copyback; this is not a hard aggregate cgroup resident/kernel-memory controller. Read [the exact boundary and measured limitations](SHELL_RUNNER.md#limits-and-their-scope) before changing those settings.

## Integration and acceptance boundary

Focused modules own workspace storage, the runner/worker, fetched snapshots and prompt working sets. Shared integration touches registry registration/authorization, bot fields and service validation, runtime/context assembly, authenticated API routes, CLI backup folders, console tool scope, editor/catalog hooks and isolated browser-fixture/port configuration. Site rendering, document blob writes, public sandbox/CSP, sync queues, remote transport, host/domain setup and production grants/configuration remain outside this feature.

For integration with concurrent document work, review these shared hooks together:

| Files | Integration behavior |
| --- | --- |
| `hortator/plugins.py` | Registers the packs, preserves the existing safe public HTTP helper, rechecks grants and adds immutable result IDs |
| `hortator/runtime.py`, `hortator/context.py` | Shares the once-per-turn extension with document tasks and bounds future prompt copies |
| `hortator/models.py`, `hortator/service.py` | Adds work-budget defaults, effective-limit validation and keyless presentation through existing configuration/cancellation paths |
| `hortator/app.py`, `hortator/cli.py` | Adds authenticated read-only inspection, runner shutdown and complete backup folders |
| `hortator/console.py`, `hortator/tool_feedback.py` | Adds concise tool scopes and discovery/reread guidance |
| `web/src/Editor.tsx`, `web/src/App.tsx` | Mounts the separate `AgentTools` controls and presents keyless plugins |
| `web/playwright.config.ts`, `scripts/seed_test_trajectory.py` | Isolates the browser port/data and adds synthetic private-inspection fixtures |

The document implementation and Documents UI are unchanged. Existing version-inspection tests account for the new tool-result evidence ID while checking that the underlying version/authorization response stays the same.

The automated workflow uses real local Bubblewrap/Bash/Pillow and real temporary storage, with simulated provider and Discord responses. It establishes neither live provider compatibility nor Discord visual/delivery acceptance. The owner coordinates integration and the final real council workflow. See [dated verification evidence](VERIFICATION.md).

## Owner decisions (preserved from AGENTS, 2026-09-23)

The date marks relocation of standing instructions, not a new product decision.
Existing decision dates and qualifications below remain authoritative.

- Workspace, fetched-document and job bytes belong outside Git and in complete backups. Preserve active references during retention cleanup. One successful document/workspace/web task start may extend a turn; switching tools must never renew that budget. Active-prompt minimization must leave original request/tool evidence intact and recheck source grants on rereads.
- On 2026-10-08 the owner chose character-based pages and recoverable saved output,
  following Claude Code conventions across the council's different model families.
  Do not use an OpenAI tokenizer to set tool page sizes. Keep the separate overall
  provider-context check and preserve original evidence before projection.
