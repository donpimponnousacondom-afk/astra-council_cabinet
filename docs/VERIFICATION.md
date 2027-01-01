# Verification record

## 2026-10-22 — Direct Discord file replies

`discord_attach` resolves saved paths through the existing scoped export handlers,
sends files with an optional message, and ends the reply in every response mode.
Generated artifacts and compatible finish companions remain supported. Its schema
stays present throughout ordinary work rounds; no export is needed to reveal it.
Only attachment-specific default guidance is migrated by exact fingerprints.

Local focused verification: **132 passed in 36.78s** across attachment sources,
default-prompt migration, direct attachment delivery, native voice delivery,
runtime validation and response-protocol configuration. Tests use isolated stores
and mocked providers/Discord. Coverage includes source ownership/grant changes,
current limits, previous-turn handles, error aggregation, snapshot cleanup,
single-generation replies, caption withholding, final-round refusal, terminal
companions, unchanged schemas after export, and partial/uncertain native sends.
Separate integration coverage exercised a real isolated image transform and direct
workspace-file send through mocked Discord. Caption Engram checks additionally
verified confirmed-only state commit and omission from public/model-readable
evidence, while private provider diagnostics retain the original arguments.
Interaction file-only delivery preserves its private response scope.

PR review additionally found tagged caption reasoning exposed in model-readable
inspection when Engram was disabled. Captions now share the existing answer
privacy boundary in stored public evidence, continuation messages and validation
errors, including invalid argument types and rejected batches. Original arguments
remain in private request diagnostics. The corrected direct-attachment/provider/
diagnostic selection passed **60 tests in 17.96s**; the preceding Engram/native
selection passed 65 tests with one test identifying missing original-caption
diagnostic retention, subsequently fixed and covered in that 60-test pass.
An initial review claim about broken direct-file anchors was disproved: the
existing level-three heading already provides the target. The unnecessary
duplicate heading introduced while addressing that claim was removed.

The larger native schema reduced headroom in the fixed 14k-context working-set
fixture: the original result remained retrievable by its evidence handle, but its
body was omitted. That fixture now uses 16k to retain its intended assertion that
a nonempty result page fits beside the existing large summary; no live context
setting or working-set algorithm changed. Full-suite checks and independent PR
reviews are separate gates and will be recorded when complete. Ruff and diff
checks pass. No live Discord send or paid provider call was performed.

Rollout changes the static schema/default prompt prefix once. Prompt layer order,
memory snapshots, live counters at the tail, unrelated frozen shell tuning and
the general deferred tool-list decision are unchanged. Actual provider cache
savings remain unmeasured.

The full local run began before the final corrections: **2,835 passed, five
failed, two skipped** in 1,022.18s. Besides the summary-capacity fixture and an
uncertain-delivery Engram assertion, it exposed two old silence-policy tool-set
expectations and a supersession capacity measurement that omitted the now-native
attachment schema. Those fixtures now account for the advertised tool while
retaining their silence/final-round and receipt-nonacknowledgement assertions.
The corrected silence suite passed 18 tests, and the corrected capacity case
passed independently. Current-head CI remains the full-suite merge gate.

Development deployment started at **2026-10-22T13:09:09+02:00** from published
`ebe7a670b42294e6bef8e2d36032f04c81a3174d`, after the dashboard build and focused
checks. Health returned HTTP 200; CI and both PR reviews were still pending.
The preceding stop at 12:40:33+02:00 caused an unnecessarily long outage of about
28½ minutes. The owner called this out; operations guidance now explicitly avoids
keeping the harness stopped solely for broad verification/review waits. No second
restart is needed for later test/documentation changes or an identical-code merge.

## 2026-10-22 — Missing-answer operational diagnostics

Completed responses without a publishable answer/tool call now produce a short
`MissingAnswer` error, linked to the request, with observed HTTP status, finish
reason, answer/tool counts and reported token usage. The console preserves ERROR
severity and distinguishes unknown counts from zero. Intentional-silence advice
is absent from this failure; actual silence-tool policy is unchanged.

Focused local verification used isolated stores and mocked HTTP. The initial
selection passed **105 tests in 37.18s** and exposed an overly broad new privacy
assertion in eight cases: it matched the word “Private” in existing tool guidance.
That assertion was narrowed to the specific private fixture strings. The corrected
eight cases plus a new Engram-only regression then passed **9 tests in 3.25s**.
Coverage includes silence enabled/disabled, native and inline reasoning, missing
and zero usage, ERROR severity/request correlation, private capture retention,
no retry/circuit penalty/recovery note, console rendering and unchanged end-cycle
and response-recovery behavior. Repository Ruff lint/format and `git diff --check`
pass. Full-suite CI and the independent open-PR reviews remain separate gates.
Sol independently ran the published initial head
`64e48563ddb47da74e3baebc4ff114d8a1935c9a`: **94 passed in 29.53s**
across console, silence, Engram integration and reply protocol tests. That review
also found old README/operations instructions still requiring an identical-code
restart; those current workflow instructions were reconciled in a docs-only
follow-up. The corrected head still requires renewed review and CI.

This change does not modify model-facing prompts, tool schemas, provider settings,
cache keys or response parsing. It does not detect nonempty incoherent answers or
claim to repair the upstream generation incident. No paid provider or Discord
validation was performed for this error-reporting change. The owner requested one
restart per task; this task's initial unchanged-code restart had already happened,
so deployment of the new reporting code is deferred to a later reload. The private
provider incident export is ignored runtime evidence, not part of the Git diff.

## 2026-10-22 — independent DeepSeek Search

Implemented `deepseek_search` as an independently granted plugin, not an ordinary
Web search engine. Existing Web search and Parallel schemas/routing stay intact.

- The focused backend gate passed **221 tests in 62.99s** across
  `test_deepseek_search`, `test_web_search`, `test_ollama_search`,
  `test_search_guidance`, `test_dumb_search`, `test_http_evidence`,
  `test_web_tool_context`, `test_plugin_hooks` and `test_console`. These use
  isolated stores and mocked HTTP; they cover Unicode bounds, complete paging,
  credentials/grants/scope, malformed/upstream failures, cancellation, deadlines,
  partial response inspection and existing search behavior. This is not a local
  full-suite claim. A subsequent test-only strengthening makes the per-bot
  credential boundary case use an empty global selection; all **24 boundary
  cases passed in 7.25s** after that strengthening.
- The final standalone dashboard build and focused DeepSeek/Ollama Playwright
  checks passed **2 tests in 18.3s** against an isolated seeded API. They cover
  provider/count persistence, invalid counts, disabled/ungranted defaults and
  unchanged bot/Web search/Parallel configuration. Successful browser scratch
  was removed after checking that no process referenced it.
- Ruff lint, repository format checks and `git diff --check` passed.
- Independent PR review found that an enormous integer relevance score could
  overflow float conversion and hide the captured HTTP handle behind a generic
  error. Bounded numeric comparison now rejects it as a response-format failure
  while retaining the original response. The final standalone regression suite
  passed **59 tests in 17.83s**, including raw-response rereading for that case;
  lint/format/diff checks passed after the correction.
- A live comparison made **three DeepSeek and three Parallel Fast searches**
  with identical short queries and five requested results. All returned HTTP
  200 and five results. Median retrieval times in this tiny sample were
  **0.442s DeepSeek / 0.545s Parallel**. Returned summary/excerpt text measured
  **4,494 / 3,347 cl100k_base tokens** respectively; these are local estimates,
  excluding tool envelopes, not model usage or an invoice. DeepSeek's SQLite
  summaries alone contained 12,327 characters, supporting complete paged
  retention rather than assuming a short summary ceiling. Parallel surfaced
  the central Python TaskGroup and SQLite WAL reference pages more directly
  for these two queries; DeepSeek returned related documentation/forum pages
  and multilingual variants. Three queries do not establish a quality ranking.
- One additional live search executed through the final standalone registry
  in an isolated temporary Kernel. It returned HTTP 200 and three sources in
  about **782ms**; its saved response was reread without another search. The
  temporary store and credential copy were removed by the probe's lifecycle.
  Live configuration and bot grants were not changed.

Probe scripts and public-result evidence are retained in ignored
`audit/2026-10-22/deepseek-search/`. An earlier engine-integration prototype and
its tests were superseded before publication; their passes are not substituted
for the standalone checks above. One early test used a nonexistent vault-delete
method; it was corrected to the existing empty-value removal API and rerun.
No live Discord acceptance, model-cache savings or provider-billing claim is
made. Current-head CI, PR reviews and deployment identity are recorded on the PR.

## 2026-10-18 — XDG application caches in task scratch

The shell now sets `XDG_CACHE_HOME=/packages/cache` and prepares that directory
through the existing scratch repair helper. No model prompt/schema text changes.

Local verification used real isolated Bubblewrap jobs with no live bot state:

- `HORTATOR_REQUIRE_SANDBOX=1 .venv/bin/pytest -q tests/test_shell_cache.py`
  passed **4 tests in 12.81s**, covering all three storage modes, saved settings
  and existing cache preservation, explicit saved cache selection, usage
  accounting, same-task reuse, task-end release and injected preparation failure.
- The broader run of that file plus `test_shell_setup_recovery.py`,
  `test_shell_limit_feedback.py`, `test_shell_scratch.py` and
  `test_shell_guidance.py` had **62 passes and 3 failures in 166.29s**. All three
  failures were an incorrectly escaped newline in the new test's embedded
  Python, corrected before the four-test rerun above. The other files were
  unchanged after their passes. Those checks include cache-directory file/link/
  socket repair, preserved contents, cache entry-limit receipts and stable schemas.
  This is focused evidence across runs, not a claimed full-suite pass.
- An isolated public-package probe adapted from the retained external audit,
  now using the implemented environment and explicit result assertions, passed
  **1 test in 15.35s**. zstd and Matplotlib installed and remained usable across
  calls; 224 conda cache files went into scratch and only five micromamba state
  entries were added to the saved tree. Matplotlib, Wget and Git discovered
  seeded saved settings. Task completion released the scratch cache/packages
  and retained saved configuration and the existing cache marker. Wget used a
  loopback HTTP server; HTTPS/HSTS behavior was not retested. Probe source/output
  are retained in ignored `audit/2026-10-18/task-cache-routing/`.
- Ruff lint/format checks and `git diff --check` passed.

These checks do not establish live Discord/provider behavior or provider-cache
savings. Full current-head CI, independent PR reviews and deployment identity
are recorded on the task PR separately.

## 2026-10-18 — temporary-file lifetime in the late filesystem notice

The existing mount-notice/schema test passed (**1 passed in 0.52s**). An isolated
temporary-store comparison assembled requests with the old and new notices:
only message 3 / the `runtime_facts` layer changed; all earlier messages and
advertised tool schemas were identical. The temporary store was removed. Ruff
lint/format and diff whitespace checks passed. No new tests were added for this
wording-only change, and no provider/cache-hit or Discord acceptance is claimed.
Publication, independent reviews, full CI and rollout are recorded on the task PR.

## 2026-10-15 — shell entry-limit receipts, package guidance and supplied lc0

The owner's Sun jobs at 18:36–18:38 Europe/Madrid returned `resource_limited`,
exit -9 and no committed changes. A read-only diagnosis traced that status to
the entry monitors. An isolated NumPy/chess installation with an instrumented
temporary worker exceeded `/workspace`'s 1,000-entry limit in 4.778s; changing
only the isolated limit to 5,000 saved 1,069 entries / 57,018,862 bytes in 5.983s.
This was diagnostic evidence, not an operator configuration change. The owner
explicitly retained the live limits.

The repair gives monitored failures a validated tree/count/limit receipt,
explains discarded filesystem changes, records effective filesystem bounds in
job results, and corrects the static model-facing install/execute instructions.
No prompt ordering or live usage counters were added to the stable prefix.

Local checks:

- New shell-feedback cases: **15 passed in 37.07s**. Actual Bubblewrap jobs cover
  all three monitored roots under Simple filesystem, Private workspace and
  disposable storage; receipts reach saved metadata and events, previous files
  survive rollback, and malformed receipts are rejected. Guidance/schema checks
  confirm usage changes leave advertised schemas unchanged.
- Added bounded-scan boundary case plus existing filesystem, workspace, shell,
  disposable shell, executable-bit and capacity suites: **112 passed, 2 optional
  public-package probes skipped in 132.48s**.
- Filesystem API and agentic-runtime suites: **12 passed**, two dependency
  deprecation warnings, **12.22s**. Ruff lint/format and diff whitespace pass.

Separately, the owner supplied the local lc0 CPU/Eigen build (2,466,192 bytes;
SHA-256 `295fbd5b7abc91f6b4ccd438b4c958367490248f13392babab74f1f5350c4e40`).
Two independent shell calls in temporary storage loaded the existing Maia weights,
reported `Lc0 v0.32.1`, and returned `bestmove e2e4` with exit zero in 0.727s and
0.773s. The binary was then installed at Sun's `/workspace/chess/maia/lc0` through
the existing atomic generation validator, while the runtime was stopped and its
writer lock held. All 60 previous regular files retained their bytes and modes;
the executable is 0700 and the filesystem has 77 entries / 108,717,044 bytes.
All configuration revisions are unchanged. The source build remains available.
The import receipt is retained in the event ledger and ignored dated audit data.
Temporary diagnostic stores were removed. This is local sandbox execution and
operator file placement, not a Discord/provider acceptance test.

The shared runtime was idle and stopped before worker protocol edits. Publication,
independent reviews, full current-head CI and final rollout are recorded on the
task PR; this entry precedes publication.

## 2026-10-15 — executable permission across saved shell calls

History review found an unresolved limitation, not a regression from PR #125:
the original shell implementation in PR #10 (`937c8b8`, 2026-09-08) discarded
executable mode on input copying, transport staging and generation save. The
October 10 workspace probe below observed it directly; Simple filesystem
inherited it in PR #100. Separate snapshot-copy and packaged-wrapper permission
handling did not repair this shell path. This conclusion covers canonical merged
history; it does not establish what a prior conversation may have promised.

Before the fix, a real isolated `/usr/bin/true` copy executed at mode 0700 in its
first call, returned as 0600 and failed with exit 126 in the next, then executed
after another chmod. Read-only inspection also found Sun's saved `chess/maia/lc0`
at 0600. No live bot binary was executed or modified for that diagnosis.

Local verification after the fix:

- `uv run pytest -q tests/test_executable_files.py` — **22 passed in 34.15s**,
  no skips. Real Bubblewrap checks exercise binary/script execution across calls
  for both storage types, direct script editing, explicit execute removal,
  ordinary nonzero exits, invalid-tree and timeout rollback, and rejection of
  missing/non-boolean executable transport flags. Local storage cases cover
  mode normalization, list/stat/read metadata, edit/overwrite preservation,
  non-executable new writes, and a mode change during snapshot validation.
- Existing filesystem, Private workspace, shell runner, disposable shell,
  capacity and snapshot suites — **107 passed, 2 skipped, two dependency
  deprecation warnings in 104.07s**. Network-opt-in probes remain separately
  gated. The large-file capacity regression still passes.
- Ruff lint/format and `git diff --check` pass. Tests use temporary stores and
  local executables; no provider/Discord or live native-library compatibility
  acceptance is claimed. The existing CPU/SIGILL report remains separate.

The shared runtime was stopped after Sun's active turn finished because the
sandbox worker source is loaded from the checkout for each job. Publication,
current-head full CI, independent Luna/Sol review and rollout are recorded on
the PR. Publication debt at this entry: the task awaits its commit and open PR.

## 2026-10-15 — capacity-derived filesystem file limit

Simple filesystem files now have a ceiling of half the effective saved capacity,
including bot overrides. Startup retires fixed file-size settings with atomic
configuration migration receipts. The dashboard displays the calculated limit;
the current contract is in [FILESYSTEM](FILESYSTEM.md).

Local validation:

- Filesystem, filesystem API, Private workspace, agentic-runtime and disposable
  shell suites, including the initial capacity cases: **71 passed, two dependency
  deprecation warnings, 57.24s**. Sandbox tests ran locally without skips.
- After adding exact-boundary and aggregate-quota coverage, the final capacity
  file passed **11 tests in 6.62s**. A real sandbox saved a 104 MiB binary, exposed
  bounded binary reads, and preserved that file and a small note when a later
  shell result exceeded 128 MiB. Temporary staged files also proved two files
  can exactly fill capacity, one excess byte is rejected, and changing capacity
  during a job is rechecked on save. Global 512 MiB and per-bot 256 MiB settings
  reach the shared storage adapter with 256 MiB and 128 MiB file limits.
- Migration tests preserve saved files, grants and other configuration, remove
  only the retired global/per-bot keys, reject stale configuration writes,
  establish idempotence, and roll back records and receipts together on failure.
- Ruff lint/format, changed-component Prettier, TypeScript compilation and
  `git diff --check` pass. An initial legacy-limit assertion and a new test's
  expected error wording were corrected to the actual contract; no production
  behavior was weakened to satisfy them.

The generated binary is a local fixture, not a live download or provider test.
Private workspace and disposable-shell limits remain unchanged. A separate
timestamp-based hash-cache experiment was rejected after same-size edits shared
the same timestamp fingerprint; no hash cache is included in this change.

Full current-head CI, Luna/Sol PR reviews and production rollout are subsequent
gates, recorded on the PR. Publication debt at this entry: the task awaits its
commit and open PR.

PR #125 review follow-up: Luna identified that the global editor displayed the
automatic limit, while individual filesystem cards showed only used/total bytes.
The cards now also display the server's effective per-file limit, making bot
capacity overrides visible. This changes presentation only; Prettier and
TypeScript checks are rerun for the correction, with fresh-head CI/reviews required.

## 2026-10-15 — plugin authoring skill and executable clock starter

The old manual's `schema({})` example could only return discovery help: the
registry intercepted its only valid argument object before executing the handler.
The versioned `council-plugin-author` skill now includes a complete keyless package
with the explicit `{"operation":"now"}` action. The manual links to that tested
source. No production registry, response protocol, grants or live plugin set changed.

Local validation: `uv run pytest -q tests/test_plugin_starter.py
tests/test_plugin_hooks.py tests/test_plugins.py` — **11 passed in 3.39s**.
The new cases load the package's declared entry point and exercise discovery
without execution, invalid arguments, winter/summer council timestamps, disabled
defaults and execution-time grant revocation. Initial test assumptions about the
help envelope and absent-key return value were corrected to the existing API;
the implementation contract was not changed to satisfy those assertions.

An isolated wheel build and `uv pip install --no-deps --target` probe also passed:
Python discovered the installed distribution's real `hortator.plugins` entry
point, the registry returned help for `{}`, and the explicit action executed in
a temporary Kernel. Scratch was removed after completion. The shared environment
was then checked and still had no `local_clock` entry point. No Discord/provider
calls, live configuration edits or runtime restart were used for these checks.
Ruff lint/format, the skill-creator validator and `git diff --check` pass.

These are focused local and packaging checks; full CI and independent Luna/Sol
reviews remain publication gates and will be recorded on the PR. Publication
debt at this verification entry: this task awaits its commit and open PR.

## 2026-10-15 — conventional dashboard favicon fallback

Live anonymous HTTP probes found `/favicon.svg` returning 200 while the browser's
`/favicon.ico` probe returned 404. The adjacent `/api/auth/session` warnings were
separate 401 requests; the console adds the authentication explanation only to
401 records. The static host now redirects GET/HEAD ICO probes to the existing
SVG when a native ICO is absent, preserving custom builds with their own ICO.

Local validation: `uv run pytest -q tests/test_dashboard_assets.py
tests/test_security.py::test_web_session_csrf_and_origin tests/test_console.py`
— **32 passed, two dependency deprecation warnings, 9.53s**. Checks cover the
unauthenticated icon, native ICO precedence, HEAD requests, unrelated missing
assets, session authentication, CSRF/origin enforcement and existing console
formatting. Ruff lint/format and `git diff --check` pass. These tests use isolated
temporary runtimes; full CI, independent Luna/Sol PR reviews and live rollout
remain separate gates. Publication debt: this change awaits publication at the
time of this local verification entry.

## 2026-10-14 — durable memory snapshots and late net changes

Strategy item 2 follows merged PR #121. Local/mocked verification passed:

- **240 tests, two dependency deprecation warnings, 55.17s** across counter
  ordering, prompt layers, both memory stores, resumable compaction, snapshot
  persistence, slash/panel behavior and Engram compatibility.
- **138 tests, two dependency warnings, 45.46s** across memory prompt/runtime
  integration, final compaction validation, provider diagnostics, end_cycle,
  background handoff, response recovery and supersession. This overlaps some
  compaction cases in the earlier run. The final eight compaction-specific cases
  also passed separately in 2.78s after extending race checks to budget/delta text.
- Final combined snapshot files: **72 passed in 17.35s**, including newly vault-known
  secret redaction and repeated slash/panel invocation pins. Additional context
  responsiveness, compaction limits/source revision and Engram integration:
  **64 passed, two dependency warnings, 18.71s**.
- The implementation helper separately passed 25 persistence/lifecycle cases
  and 29 existing reset/snapshot cases. Ruff lint/format, frontend TypeScript
  and the existing inspector's Prettier check passed.

Tests prove unchanged early snapshot/history bytes after repeated writes, new
keys and deletions, as well as early-memory reuse when conversation grows.
Complete replacements coalesce per key; empty values remain distinct from deletion.
Mocked generation loops make two real tool writes in each scope, retain the same
pin/schema/prefix and send fresh deltas before successful final delivery.

Persistence cases cover reopen/restart, scoped/current grants, custom roles and
note wrappers, empty initial stores, missing delta placeholders before inference,
full/selective restore and notes-only deltas. Compaction cases cover a fresh pin
that fits when old-pin-plus-delta would not, later failed/truncated chunks,
resumption, final-fit failure, cancellation, edits during final validation, and
transaction rollback after writing the candidate pin. All preserve canonical
notes and validated chunks as applicable; only successful final promotion changes
the summary and pin together. Initial fixture failures matched generic prose
instead of exact serialized note values; assertions were corrected without
weakening grant checks.

Independent published-PR review found a real projection defect: a newly
vault-known credential in a saved key leaked through the deletion delta, and a
credential requiring JSON escaping survived string redaction of the old wrapper.
Parent regression probes confirmed both. The correction redacts complete saved
records before comparing keys and substitutes their exact serialized representations
in the frozen wrapper. It preserves custom roles, repeated placeholders and embedded
historical counters without rewriting saved pins. A parent-raised key-collision
case was independently reproduced by Sol; duplicate projected keys now fail locally
instead of silently losing one note. Final focused suite: **82 passed in 20.65s**;
Ruff lint and format passed. These probes use fake credentials only.

These are local implementation checks, not live cache-hit or cost measurements.
No provider/bot settings, saved note content, live context resets or tool-list
restrictions were changed. Full current-head CI and independent Luna/Sol review
remain PR gates. Publication debt: 0 unpublished commits after the corrective push to PR #122;
review and current-head CI remain separate gates.

## 2026-10-14 — stable schema descriptions and late memory counters

This first strategy PR moves only live channel/global budget guidance and
research task/capacity status after conversation/tool exchanges. Current notes
remain before history. Snapshot/delta epochs are the next scoped PR; this change
does not claim that memory writes already preserve the history prefix.

Local checks: **81 passed, two existing dependency deprecation warnings, 24.02s**
(memory budgets/global integration, prompt layers, provider diagnostics and
stable-schema cases); **79 passed in 15.80s** (runtime research status, slash
commands and response-protocol configuration); **18 passed in 5.47s** (counter
ordering, roles, scope/grants and both conversation-growth/budget-change prefix
regressions). The helper's broader schema/research/plugin run separately passed
129 cases, overlapping the 81-test run. Ruff lint/format, changed frontend
Prettier and TypeScript pass.

The runtime capture verifies refreshed researcher status and its removal from a
tool-free final round. Existing `{}`/error help and backend quotas remain live;
no tool-list or bot configuration changes are included. These are local/mocked
checks, not provider cache-hit or dollar-savings measurements. Full current-head
CI and independent Luna/Sol reviews remain PR gates. Publication debt: this task
until its commit is pushed and its PR exists.

## 2026-10-14 — Revert PR #119 at the owner's request

The owner rejected moving channel/global memory after the growing conversation.
The complete revert restores application, tests and dashboard source to PR #118
(`a71885c6a9d7c08e8f8b4995e2c0dd537d3e2ea8`). Only this verification history and the
new PLAN decision differ from that baseline. No runtime storage/configuration
mutation or replacement caching design is part of the change.

The original PR passed its implementation checks, but those checks did not assess
cache reuse for unchanged memory after conversation growth. Natural Curie traffic
showed 25,744 cached / 47,757 input tokens (53.9%), with a 57,476-character global
memory block after the transcript. Earlier captured requests at comparable total
sizes included 47,888 / 50,399 (95.0%) and 35,840 / 39,864 (89.9%). These are observed
provider reports, not a controlled savings benchmark or proof of upstream eviction.
The rollback follows the owner's explicit decision; subsequent design is deferred.

Local rollback checks: **96 passed, two existing dependency deprecation warnings,
28.67 s**, covering channel/global memory budgets, prompt layers, provider
diagnostics and research cycles. Ruff lint/format, frontend Prettier and
TypeScript passed. A tracked-tree comparison against PR #118 found differences
only in PLAN and this verification record; application, tests, dashboard and
dependency files match the earlier baseline exactly. These are local/mocked
checks, not a claim of restored live cache hit rates. Full current-head CI and
independent Luna/Sol review remain publication gates.

## 2026-10-14 — PR #119 verification (historical; implementation reverted)

Local focused verification: **261 passed, 2 existing deprecation warnings in
71.84 seconds** across prompt assembly/cache stability, both memory stores and
budgets, research adapter/cycles/fanout/status, slash commands and response
protocol configuration. A separate six-test research-status run passed in 2.07 s.
Mocked provider captures exercise two memory writes and a repeated identical
write across three requests: static input and prior tool exchanges remain
identical, advertised schemas remain identical, and fresh scoped notes/budgets
appear after exchanges. Both system/user template roles and ordinary/slash/panel
assembly are covered, including disabled layers and revoked current grants.

Research probes exercise real local admissions and batch/slot enforcement with
mock workers; advertised schemas remain stable while helper/status text changes.
A mocked runtime request verifies late status and its removal in a tool-free
final round. Existing quota overshoot/consolidation and dynamic `{}`/error help
remain covered. Initial test editing exposed a nullable assistant-content case
in a test assertion; the assertion was corrected and the combined suite passed.

Ruff lint/format, changed frontend Prettier, TypeScript and isolated Vite build
passed. The prompt inspector uses the backend's new placement order and labels
memory in the tail. Build output was `/tmp/hortator-cache-stable-ui`, not the live
bundle. Tests use isolated storage; no live provider or Discord validation is
claimed. No saved configuration, note content/timestamp or access policy changes.
Full GitHub CI, Luna/Sol published-PR reviews and rollout remain separate gates;
follow their PR evidence. The preceding read-only CSV correlation and derived
request metadata remain under ignored `audit/2026-10-14/curie-cache/`.

PR #119 follow-up: Luna found a stale placement table in PROMPTS; it now agrees
with the new memory-tail contract. CI at `543bc26` ran **2,399 passed, 31 skipped,
1 failed**: the provider-diagnostics replay test assumed the assistant was always
the third message from the end. Moving memory after tool exchanges invalidated
that position. The test now finds the unique assistant tool call and checks its
exact call, reasoning and immediately following matching tool receipt; all
privacy/redaction checks remain. Diagnostics plus the cache/status regressions
then passed **29 tests in 8.91 s**, with two existing deprecation warnings.
The failed CI run is not a passing gate; fresh-head CI and both delta reviews
remain required. No application change was needed for this fixture correction.

Use the [newest-first chronology](history/VERIFICATION_INDEX.md) to navigate older
entries. New entries follow the [evidence template](verification-template.md);
historical claims retain their original date and scope.

## Engram character-only memory budget (2026-10-14)

Base: `fa9d4b126fe04a2b99dbf753d18a1379def108c4`; task branch
`feat/engram-character-budget`. Remove the token acceptance ceiling, configuration
control and generated/default budget instructions; retain character limits,
diagnostic token measurements, saved state and delivery/coverage semantics.
Startup strips only retired Engram fields with atomic audit receipts. Both known
unedited shipped instruction versions upgrade; custom prompts are preserved and
the legacy token placeholder resolves to `unlimited`.

Local verification: existing Engram/integration/response-protocol/prompt-layer
suites passed **155 tests**, two dependency warnings, 34.28 s. The focused
character-budget module initially passed 18 cases in 3.85 s; coverage includes
Unicode/token-dense state, confirmed delivery, migration preservation/rollback,
restart/idempotence, retired API fields, prompt upgrades and legacy feedback.
A further case covers the original shipped instruction version found still in
use during a read-only fingerprint check. The final 19-case module plus the
response-protocol configuration suite passed **65 tests in 12.59 s**.
Ruff lint/format, changed frontend Prettier, TypeScript and an isolated Vite build
passed. The existing Engram configuration Playwright test, updated for the removed
control, passed **1 test in 6.0 s** against isolated storage and port 18000.

Classification: synthetic provider/delivery evidence and isolated SQLite/browser
checks. No live model or Discord calls and no production configuration writes.
The dashboard build went to `/tmp/hortator-engram-character-ui`, not live
`web/dist`. The owner explicitly reserved the restart while a long task runs:
publication, reviews and merge may proceed, but deployment waits for their go-ahead.
Required GitHub checks and independent PR reviews remain separate gates.

## Resumable compaction chunks (2026-10-14)

Base: `3f0d4be65ac59eb8ede3d0c2942359e76ac697ef`; task branch
`hotfix/resumable-compaction`. Local focused existing contracts: 59 passed,
2 dependency deprecation warnings in 17.01 s (`test_compaction_limits.py`,
`test_context_responsiveness.py`, `test_context_reset.py`, `test_snapshots.py`).
The new resume suite adds 22 regression cases. Together with context-reset and
snapshot coverage it passed 51 tests (2 dependency warnings) in 16.97 s.
Coverage includes restart, failure/cancellation, prefix/prompt invalidation,
new/pending messages, scoped restores/resets, atomic promotion and final-budget
failure followed by promotion with no further model calls.
Ruff lint/format, dashboard Prettier and TypeScript checks passed. The first
Prettier invocation used the repository root with a web-relative path and found
no files; rerunning from `web/` checked the intended file successfully.

Classification: isolated SQLite and mocked provider requests, including real
batch construction and summary validation. No live provider calls or bot settings
were changed. The current Sun activation remains on the existing runtime; no
reset/restart was used to apply this work while it was running. Required published
PR reviews and full CI are separate from these local checks.

PR #117 review correction: Sol independently reproduced an edit occurring after
the final source reread but before promotion. Added a persisted channel mutation
revision, checked inside the promotion transaction; ordinary append-only arrivals
remain valid. Five deterministic concurrent edit/deletion/reply-arrival/append
cases passed in 1.80 s. The implementation's existing resume/responsiveness/snapshot
subset passed 45 tests in 15.45 s with the same two dependency warnings. New race
tests initially matched the wrong error wording; corrected assertions, no weakened
state checks. Reviewer delta assessments and full CI must target the corrected head.

## Actionable tool argument feedback and shell scope help (2026-10-13)

Commit: base `b8d17a08dcd82b1ca5df2e74339a1d4fbc316579` plus task changes;
dirty at start/end: true/true. Backend scope: focused `test_tool_feedback.py`,
`test_memory_pagination.py`, `test_filesystem.py`, `test_shell_runner.py`.
Initial result: 142 passed, 2 failed, 2 skipped in 97.87 s. Both failures were
new tests incorrectly comparing advertised descriptions (which append shared
usage guidance) with the unwrapped help description. Corrected those assertions;
the two-case rerun passed in 0.81 s. Ruff lint and format checks passed.
Frontend/build/browser tests: not run locally for this backend/help-only change;
the published PR's required full backend/frontend check remains the merge gate.

Classification: mocked tool integration plus real local sandbox tests. No live
provider or Discord calls, bot setting changes or memory edits. The skipped
shell checks are the existing opt-in package-download tests. Regressions cover
both memory stores, nested false-property paths, simultaneous validation errors,
unchanged saved notes, filesystem shell advertisement/help/validation, and
old-job refusals for filesystem, workspace, legacy and disposable storage.
Foreign-bot/channel refusals continue to hide storage details. No ownership,
imported-original, end-cycle or scheduling behavior is changed here.

Publication follow-up: the parent found and reproduced an additional archived-job
test matching the old generic refusal string (one failure, one pass before
stopping). Its assertions now distinguish foreign scope from another response
cycle while retaining archived-record rejection. The full archival file passed
9 tests in 0.29 s; Ruff lint/format including scripts passed. This was a
parent-discovered test-contract mismatch after the reviewers' initial digests;
the corrected head requires both delta reviews and fresh CI.

## Immutable end_cycle recovery and strict failure budget (2026-10-12, after #111)

The owner rejected answer regeneration and repeated invalid finish loops. The
runtime now freezes the first usable failed answer with its original request,
parsed Engram and context coverage. Confirmation exposes terminal tools only;
`end_cycle {}` publishes that exact draft and ignores replacement prose/state.
The configured strike limit is a hard count of failed protocol responses: two
permits one failure and one confirmation chance, one stops on the first failure.
An empty finish without a draft stops immediately. Independently valid permitted
writes complete once even when that finish has no answer; a failed companion
stops without publishing a potentially false success claim. No recovery replays
actions or asks for regenerated text.

The retired draft toggle is removed by an audited startup migration. The new
versioned protocol prompt leaves owner overrides intact. Only exact unedited
previous common defaults receive corrected terminal-tool/publication wording.
The `end_cycle {}` help now describes execution, not a usage query. Updated UI
help exposes the failure limit and immutable confirmation behavior.

Pre-commit local checks on base `66bae65` plus these edits:

- End-cycle, boundary, recovery, configuration and tool-feedback suites:
  **188 passed**, two existing dependency warnings, 46.04 s.
- Existing browser response-controls fixture: **1 passed**, 11.6 s; confirms
  save/reopen, bounds, inactive controls and unrelated bot/plugin preservation.
- Ruff lint/format, frontend formatting, TypeScript and isolated Vite build:
  passed. T3 collaborative preview inspected the isolated fixture, changed the
  mode and opened the new draft help; the retired checkbox is absent.

The regressions use synthetic provider and Discord transports. They reproduce
empty finish + global-memory write, immutable answer/Engram confirmation,
hallucinated repeated actions, strike limits, incomplete output, delivery
failure/uncertainty, cancellation and revoked access. Source/confirmation request
provenance and mismatched draft hashes are checked. This is not a claim that a
live model can produce text and tool calls together; no live provider/Discord
probe or production setting change was made. Full GitHub checks and independent
published-PR reviews must settle on the final head before merge.

CI follow-up, 2026-10-13 Madrid: run `38313629141` on `0889b31` reported
**2 failed, 2,253 passed, 31 skipped** (604.81 s). Both failures were the same
stale identity-prompt phrase assertion in `test_plain_content_is_the_final_answer_without_a_reply_tool`,
one for string content and one for ordered text parts. The mock provider raised
before returning either fixture response. A focused local reproduction failed
both cases. The test now checks the current ordinary-content/protocol guidance
outside the mock handler and retains the exact once-only delivery assertions;
the full reply-protocol file then passed **15 tests** (4.85 s), with Ruff clean.
This is a corrected test-contract regression, not a claim of a green full suite.
The browser suite separately passed **76 tests** (2.7 min) on runtime tree
`0d74f89`; `0889b31` changed only the API reference. No live rollout occurred.

## Reply behavior controls and audit closure wording (2026-10-12, after #110)

The owner's screenshot showed the new checkboxes/descriptions running together:
the active workbench had no `.checks` styling. Response controls now have their
own Reply behavior fieldset, only the selected mode's controls, aligned checkbox
rows, short descriptions and native keyboard-accessible help disclosures. Mode
changes preserve inactive values. No protocol defaults, bot configuration,
grants, backend validation or frozen legacy UI changes are included.

The external auditor's `CLOSURE.md` was read. Their five PR #110 defect findings
were already corrected before that merge; their remaining companion-error wording
is corrected here to say the finalization round cannot retry actions. Accepted
larger follow-ups and owner-reserved policy decisions remain separate in PLAN.

Pre-commit checks from clean base `9cde715` with this task's edits: **46 passed**
across end_cycle and boundary suites, two existing dependency warnings, 17.64 s.
The extended existing browser fixture passed **1 test** (12.0 s total), checking
mode-specific visibility, zero/bounds, save/reopen, inactive-value preservation,
unchanged other bot/plugin state, keyboard help without changing the checkbox,
and separated/aligned nonoverflowing controls at 1440- and 1024-pixel widths.
Screenshots were inspected. The collaborative preview returned unavailable on
both status and open; the repository's isolated Playwright fixture supplied the
browser evidence. TypeScript/Vite and changed Python lint/format checks passed.
The test build lived in `/tmp/hortator-reply-controls-build`; the running dashboard
was not overwritten with uncommitted assets. No live provider/Discord sends or
production bot configuration edits were made. Final-head CI, broader browser
checks and independent PR reviews belong to the published PR digest. Logs and
screenshots are retained under ignored `audit/2026-10-12/reply-controls/`.

## end_cycle response protocol (2026-10-12, later)

```text
Commit: implementation on local branch feat/end-cycle from bd0ceb2e16c82436d75c9db9f54a588e91e454da; dirty at start/end: false/true (checks ran before this commit)
Backend scope: full collection (uv run pytest -q, worktree venv, Python 3.14)
Backend result: 2223 passed, 2 skipped (opt-in package downloads), 0 failed; one collection error came from running with -p no:logging and the same test passed alone with the plugin; duration 620.59 s
Frontend format/build: passed (prettier on changed files; npm run build = tsc -b && vite build); build 1.66 s
Browser tests: passed; scope "response protocol controls preserve zero, bounds and unrelated bot configuration" on the isolated port-18000 server; 5.8 s
Evidence: terminal output in the implementing session; no result JSON (check.sh was not used)
Classification: synthetic provider/Discord fixtures and local SQLite integration only
Live checks: none
Limitations: no PR, no GitHub Actions run and no Luna/Sol review yet; no live model or Discord validation; the full Playwright suite was not run
```

Implemented by the external auditor at the owner's request, for the project agent
to publish, review and merge under the standing workflow. The change adds the
`end_cycle` mode behind the existing per-bot `response_protocol` setting with
`narration_strikes`, `publish_retained_draft` and `notify_incomplete_cycle`,
the no-argument `end_cycle` terminal tool, retained text-only drafts with one
finalization round, strike-based finalization for narrated action batches,
write-only companions executed before publication, an optional incomplete-cycle
subtext notice with a three-failure pause, and a `cycle.ended` ledger event for
every turn in every mode. `narrate` and `progress` bots run their previous code
paths; the 120 existing progress, boundary, Engram, prompt-layer and console
tests passed unchanged before the new suite was added.

New `tests/test_end_cycle.py` (23 tests) covers: publication with the tool,
absence of the tool in other modes, draft retention and bare-`end_cycle`
publication, draft replacement, the disabled-draft rejection, text again during
finalization, missing-text rejection with retry, argument rejection, write
companions before publication, failed companions withholding text with one
finalization, read companions rejecting the batch, silence exclusivity, two
strikes then terminal-only schema, single-strike finalization, refused actions
during finalization, tool-only rounds not striking, the public notice with
streak pause, notice off by default, streak reset after an answer, unchanged
narrate/progress behaviour, and `cycle.ended` for every protocol.
`tests/test_response_protocol_config.py` now asserts the implemented value,
strict strike bounds, public defaults and the end_cycle prompt variant.

Initial handoff gaps, addressed in PR #110 follow-up below: no Engram-suffix test on the `end_cycle` path (it
reuses the shared final-publication helper that the existing Engram tests
cover); no slash-command `end_cycle` test; the incomplete-cycle streak is
in-memory and resets on restart by design.

### PR #110 review corrections

The project agent published the implementer's clean `ec10a6d` snapshot and opened
PR #110, then started independent Luna/max and GPT-6.1 Sol/high GitHub-PR reviews.
Sol and the parent independently reproduced terminal Engram state being skipped
for `finish_reason=tool_calls`; Sol also reproduced `stop` plus a terminal call
being rejected by Engram staging. The engine now explicitly identifies its
validated terminal call after successful companions. Engram staging checks that
call against the stored response and retains its ordinary delivery/coverage
checks. Mode-specific wire guidance permits this final boundary; retained drafts
keep their original request identity. No intermediate or failed answer gains
memory acceptance.

Sol reproduced companion writes bypassing the terminal-only finalization schema,
and missing `cycle.ended` events on context-preparation failure. Luna independently
identified the latter before learning of Sol's finding. Companions are now rejected
at finalization/action-budget boundaries, and cycle evidence exists before context
preparation. Rounds count attempted model generations including the final reply.
Sol also reproduced per-invocation slash streak resets and a second edit overwriting
the notice. Slash/panel runners now share the bot/channel streak; an already-sent
cycle notice is the single receipt, while existing failure acknowledgements remain
when optional notices are off/suppressed. Cancellation remains cancellation.

Luna independently found the dashboard preview selecting narrate for end_cycle.
A browser regression failed with that wrong preview before correction, then passed
with the actual end_cycle template and draft strike/retained settings. It also
checks numeric validation, persistence/reopening, mode reversal, and unchanged
other bot/plugin settings. Initial syntax concerns from running an older host
Python were retracted: the project requires Python 3.14 and the published syntax
is valid there; no syntax workaround was applied.

Luna's delta review then found successful `discord_attach` preparation missing
from the cycle's action count. The parent reproduced the delivered attachment
with an undercount, corrected that successful branch, and verified help/invalid
preparation stay uncounted. The combined end_cycle suites passed **46 tests**,
2 existing dependency warnings, 17.26 s; lint/format and diff checks passed.

Corrected focused backend checks: **239 passed**, 2 existing dependency warnings,
62.25 s, across end_cycle and boundary, Engram unit/integration, progress/boundary,
slash and protocol-configuration suites. The expanded browser fixture passed
**1 test** (11.7 s total). Python lint/format, frontend format and TypeScript/Vite
passed. All provider/Discord interactions are fixtures. New end_cycle paths cover
Engram success and misses, retained-source identity, filtering, failed/uncertain
sends, cancellation, companion failures, terminal budgets, preparation failures,
slash receipts/streak reset, and revocation before notices.

The standard full local gate started clean on `ec10a6d` while these corrections
were subsequently made. Its source-before/source-after metadata and result belong
to that run, not a claim of a full corrected-head run. Final published-head CI,
delta reviews and browser evidence are recorded in PR #110's digest; focused
passes alone do not establish complete readiness. Detailed reproduction/logs are
retained in ignored `audit/2026-10-12/end-cycle-pr/` in the canonical repository.

## Response protocol controls, PR 1 (2026-10-12)

Classification: synthetic provider/Discord fixtures, local SQLite integration,
dashboard fixture checks and a read-only production-ledger query. No live model
probe, Discord test post or bot opt-in was performed. Base:
`c1b893ca46de1e584e996caa43cbdb574b13036f`; implementation checks ran uncommitted.

The external-audit round-2 reply was delivered before implementation and is
retained in ignored `audit/2026-10-12/fable-external-audit/round2/REPLY.md`, with
supporting evidence alongside it. The owner then deferred the five `end_cycle`
decisions and all audit §6 policy decisions. This change implements PR 1 only:
per-bot mode/defaults, bounded best-effort progress, mode-aware editable guidance
and passive ledger reporting. No terminal tool or policy change is included.

Regression coverage exercises legacy narrate behavior, strict cap validation,
saved prompt preservation, normal/slash/panel contexts, multiple narrated action
batches, private notice placement, task extensions, unavailable send slots,
definite/uncertain failures, optional-send timeouts, cancellation, superseding
human input, revocation, deadlines, fragmented SSE and final-only Engrams.
Reporting tests cover historical revisions, interrupted output, whitespace,
bounded sampling, read-only WAL access and CLI execution without vault/runtime
initialization. A focused browser fixture covers mode selection, cap zero and
validation, prompt previews and preservation of other bot/plugin configuration.

Focused backend command: `uv run --frozen pytest -q
tests/test_progress_messages.py tests/test_progress_boundaries.py
tests/test_engram_integration.py tests/test_response_protocol_config.py
tests/test_response_protocol_report.py tests/test_prompt_layers.py`:
**129 passed**, 2 existing dependency warnings, 32.01 s, exit 0.

The focused browser fixture passed (1 test, 5.9 s), as did TypeScript/Vite,
frontend formatting and Python lint/format. Its initial failure was the test
matcher's unsupported treatment of a disabled HTML `option`; the corrected
assertion reads the actual DOM `disabled` property. An existing intermediate
Engram test also needed explicit progress opt-in after the default changed;
its corrected case passed. Full-gate and independent published-PR evidence will
be recorded on the PR after completion; focused results do not establish either.

At `2026-10-12T18:41:47.755719Z`, the new read-only report inspected the previous
24 hours: 127 completed generation requests, 70 text-only and 57 tool-only,
zero mixed/interrupted/unreadable records, and no row-limit truncation. The two
historical bot/model groups both had unknown mixed-output capability in this
sample. This is retained-response evidence, not a test of provider capability or
Discord delivery. The exact aggregate report is retained in the ignored audit
folder; no response text or tool arguments are printed by the command.

PR #109 review follow-up: Sol independently reproduced `aiohttp.ClientPayloadError`
and `ServerDisconnectedError` escaping the optional progress boundary. The parent
confirmed both failures before correction (2 failed), then included `ClientError`
in that boundary while retaining cancellation/access/deadline checks. The full
progress and boundary suites passed afterward: **41 passed**, 14.62 s. The
original-head full local gate was already running; its source metadata must be
read alongside this delta evidence and the corrected-head GitHub checks, rather
than mislabelled as a full local run of the corrected head.

Luna independently reproduced a second failure: uncertain progress advanced
`last_sent`, but the final reply did not qualify for same-turn continuation and
waited the full personal cooldown (about 600 seconds in the reproduction). The
parent reproduced the wait before correction, then included same-turn `unknown`
progress in the continuation check. No uncertain text is retried; room spacing
and future-turn cadence remain unchanged. The two progress suites passed after
both fixes: **42 passed**, 15.19 s. Each pushed head requires renewed published-PR
review and current-head check evidence.

The original full local gate completed backend **2,187 passed, 2 skipped** (opt-in
package downloads), 2 dependency warnings, 618.98 s. Locked dependencies, lint,
format, evidence-runner tests and frontend build passed. Browser results were
**75 passed, 1 failed**: an existing SSE-table test saved the new value but opened
an editor before the dashboard received its post-mutation refresh. The trace
showed the API's false/revision-2 value while the editor retained true/revision-1.
The gate exited 1; metadata and failure trace are archived under the ignored
`round2/pr1-full-gate-evidence/` folder. This is not a complete passing gate.

Sol implemented the narrow verification repair: disable record-title editing
during table actions and guard alternate editor entry points until refresh
finishes. A deterministic held-refresh regression failed before correction;
afterward the SSE/Quick Open/existing pending-editor fixtures passed **3 tests**
in 16.6 s, and TypeScript/Vite and formatting passed. Sol's role in this delta is
implementation, not an independent review of his own repair; independent review
and full-browser rerun evidence belong to the final published-head PR digest.

## GitHub PR workflow authorization (2026-10-12)

Classification: owner decision, documentation and operator-helper checks; no bot
behavior or live Discord/provider validation is claimed by this entry.

The owner authorized automatic task-branch commits, pushes and PR creation to
main, followed by independent Luna/max and GPT-6.1 Sol/high reviews of the actual
published PR. Latest verified newer successors in those families are permitted;
older Sol models are excluded. Both reviewers monitor GitHub Actions/current-head
checks and post their own comments. The parent may assign fixes to available
reviewers, and local rollout can proceed after PR opening and successful local
checks while CI/reviews continue. The owner clarified that this standing workflow
also includes the agent completing GitHub squash merges after both reviews and
passing required checks. Earlier owner-only merge wording was a documentation
error, not an approval gate. Local implementation commits/merges on main and
direct pushes to main remain forbidden; approved GitHub PR squash merges are
the normal completion path.

This decision supersedes earlier no-automatic-push, owner-only merge, local-review
fallback and CI/review-before-local-rollout instructions. The prior dated records
below retain their actual scope, including local-only reviews and periods without a published
PR. They are not remote review or current-head CI evidence. Actual publication,
review comments, Actions results and rollout receipts must be recorded after
they occur; none is inferred from this authorization. See the
[decision](PLAN.md#github-pr-workflow--owner-decision-2026-10-12) and
[procedure](OPERATIONS.md#independent-pr-review-and-check-monitoring).

The operator helper now refuses `--refresh` before touching Screen unless an
open same-repository PR matches the exact local branch/head and targets main,
directly or through a registered native stack. Empty placeholders at the known
origin/main remain usable. Focused verification: **33 tests passed** in 3.14 s
(`uv run pytest tests/test_next_feature.py -q`), Ruff formatting/lint and diff
whitespace checks passed. These tests use isolated repositories and simulated
GitHub responses; they do not restart the shared runtime.

The original eleven unpublished commits after #94 were pushed without rewriting
their local history and opened as **PRs #95–#105**, registered in native GitHub
stack **#106** rooted at main. At publication, Actions were running; no passing
remote verdict is implied. Each PR was linked to this thread. The installed
`council-pr-babysitter` skill was aligned with the new policy and its skill
validator passed. Publication receipts and original-SHA mapping are preserved
in ignored `audit/2026-10-12/pr-recovery/`. The proposed `end_cycle` behavior is
explicitly outside this change.

Remote review and Actions exposed faulty intermediate layers: #95 failed
frontend formatting, #97's micromamba metadata-thread environment setting was
ineffective, and #99 failed its mounted-shell help/schema test and had an
inspector paging defect. Each immediate successor already contained the fix.
The owner authorized consolidating **#95 into #96, #97 into #98 and #99 into
#100**. The three intermediate PRs were closed as superseded, with `merged_at`
remaining null. Changing the successors' bases exposed both original commits
in each combined diff; no commit or source tree was rewritten. The original
stack #106 was dissolved and the nine remaining PRs registered in native stack
**#108**, rooted at main. Original review/failure evidence remains on the closed
PRs. Both reviewers were assigned the combined successor diffs; their verdicts
and current-head checks must be read from those PRs. No PR was merged and no
runtime restart was performed during this consolidation.

## Progress messages and provider-error display (2026-10-12)

Base: `6fe871c`; focused checks ran with the implementation uncommitted.
Read-only production evidence: Caterpillar's `req_258a13adda774c4cb092` at
09:07 Madrid returned a text-only “Seared” with `finish_reason=stop`, zero calls,
and `global_memory` available. Her later `req_657ea25558a94d46b54d` emitted the
write, completed at 09:09:44. Loki's earlier write was executed before his final
reply. No memory call was discarded in this incident. Another retained MiMo
response contained both text and calls, confirming that the route can carry both;
this does not establish why a model chose not to call a tool.

Focused command: `uv run pytest -q tests/test_progress_messages.py
tests/test_engram_integration.py tests/test_console.py tests/test_provider.py
tests/test_prompt_layers.py`: **107 passed**, 2 dependency warnings, 31.67 s.
Earlier draft checks had 3 new-test failures because successful memory writes
return `saved:true`, not `ok:true`; assertions now use the actual receipt shape.
Ruff lint/format and `git diff --check` passed. The final Engram-to-outbox regression
and complete gate are recorded with subsequent evidence; this focused count is
not a full-suite result. Tests use temporary SQLite and synthetic providers and
Discord transports. Production requests were inspected only: no live calls,
Discord test posts or configuration changes were used for diagnosis.

Full checks, independent Luna/Sol reviews and deployment evidence belong in
`audit/2026-10-12/progress-messages/`. No PR has been published and remote CI
monitoring has not started.

The complete `HORTATOR_REQUIRE_SANDBOX=1 ./scripts/check.sh` gate passed at clean
`dbc41293d7d3b96ae7f1a7a34725c4500553abd2`, exit 0, 776.743 seconds overall.
Backend: **2107 passed, 2 skipped**, 2 dependency warnings, 613.24 seconds.
The two skips are opt-in public package downloads; local sandbox tests were
required. Locked dependencies, lint, formatting, four evidence-runner checks,
frontend formatting/build and **75 Playwright tests** passed (browser command:
152.796 seconds). Original result JSON, JUnit and full log are archived there.

Independent initial reviews: Luna/max found one low-severity documentation
ambiguity in the typing paragraph, now clarified to distinguish completed
progress from incomplete stream fragments. GPT-6.1 Sol/high reported no actionable
findings and ran 18 focused tests plus an isolated inline-reasoning-only/tool
response probe. Both found no runtime regression. Their exact timings, checks
and limits are in `reviews-initial.json`; usage/cost was not measured. The final
documentation-only delta and rollout receive separate receipts; full checks do
not constitute live model/Discord acceptance.

## Simple filesystem implementation (2026-10-10)

Commit: implementation based on `91e630e6a525ee40014615f6a2f62562abe484e8`;
working tree dirty during focused checks. Final review/deployment revisions are
recorded in the ignored `audit/2026-10-10/simple-filesystem/` evidence.
Backend scope: `HORTATOR_REQUIRE_SANDBOX=1 uv run --frozen pytest -q
tests/test_filesystem.py tests/test_filesystem_api.py tests/test_workspaces.py
tests/test_shell_disposable.py tests/test_snapshots.py tests/test_agentic_api.py
tests/test_prompt_layers.py`.
Backend result: **88 passed**, 2 dependency deprecation warnings, exit 0,
64.00 seconds. Earlier draft failures exposed a legacy task field used after
filesystem save and an incorrect profile field in a new test; both were fixed
before this passing run. Static lint, formatting and `git diff --check` passed.
First full repository check: **1 failed, 2089 passed, 2 skipped**, exit 1,
626.70 seconds for pytest; frontend checks were not run after that failure.
The all-tool discovery contract exposed an extra help-schema wrapper in the new
mounted Bash variant. Removing it keeps the configured timeout constraint,
argument validation, advertised schema and empty-call help consistent. Added
regressions cover that agreement. Both independent reviewers also found the
dashboard directory-cursor continuation bug; it is corrected with a real-store
browser regression for directory pages, byte pages and root navigation.
After those corrections, `uv run --frozen pytest -q tests/test_tool_feedback.py
tests/test_filesystem.py tests/test_agentic_api.py` passed **88 tests** in
36.26 seconds, with 2 dependency warnings, exit 0. The fixture-only API check
also passed 2 tests in 3.27 seconds.

Corrected full gate: `HORTATOR_REQUIRE_SANDBOX=1 ./scripts/check.sh`, clean
`edefc3bdc6fbc881303f7a3d39992f90d29c9a66` at start and end, **passed**, exit 0,
762.09 seconds total. Full pytest: **2090 passed, 2 skipped**, 2 dependency
warnings, 601.23 seconds. The skips are the two opt-in public package-download
checks; local sandbox execution was required. Locked dependencies, Ruff lint
and formatting, four verification-runner checks, frontend formatting and build
all passed. Full Playwright: **75 passed**, 150.423 seconds for its command.
The additional focused browser run passed both the new filesystem inspector and
existing agent/document inspection tests (2 tests, 8.3 seconds). Manual T3 preview
inspection used the isolated port-18000 fixture, with no configuration writes.

Both independent initial reviews (Luna/max and GPT-6.1 Sol/high) found the
cursor bug. Neither found the extra schema wrapper before the full gate caught
it. Both reviewed correction `edefc3b` with no new findings; Sol independently
probed per-bot timeout overrides and rejection before execution with and without
the legacy workspace grant. Final documentation/review and rollout receipts are
kept in the ignored evidence directory. No PR is published and remote CI
monitoring has not started.

After the checks stopped, seven confirmed inactive project-owned test/browser
fixture directories were removed (9,185,681 logical bytes). Logs, the first
failure's JUnit, corrected gate evidence, screenshot and review comparison were
preserved in `audit/2026-10-10/simple-filesystem/`. No production backup or
runtime data was removed.

Classification: real local Bubblewrap execution and temporary files/SQLite;
local ASGI inspection and synthetic package/source data. No live model/provider
requests, Discord sends, production filesystem migration or bot grant changes.
Coverage includes cross-channel same-bot storage, foreign bot separation, rename
and store reconstruction, optional discovery without filesystem creation,
complete argument errors, usage presentation, quota cleanup, protected imports,
artifact preparation, both global and per-bot unmount/re-enable, transitive
evidence authorization, in-flight disable, busy scope, invalid-tree/timeout
rollback, legacy task coexistence, prompt-tail mount notices and full snapshot
byte/database inclusion. These are not live bot acceptance checks.

## Simple filesystem planning: package reuse and child cleanup (2026-10-10)

Commit: `91e630e6a525ee40014615f6a2f62562abe484e8`; dirty at start/end:
true/true (planning documentation only).
Backend scope: no pytest collection; isolated diagnostic with the existing
`Workspaces` and `ShellRunner`, real Bubblewrap, temporary SQLite/files, and a
locally generated synthetic wheel. Five shell calls completed with all probe
assertions satisfied; diagnostic exit 0. Duration was not recorded.
Frontend format/build and browser tests: not run; no implementation changed.
Evidence: `audit/2026-10-10/simple-filesystem-planning/package-process-probe.json`.
Classification: real local sandbox integration, synthetic package, no network
package downloads, live bot/provider calls, or Discord activity.

Observed outcomes:

- `pip install --target /workspace/vendor` saved a pure-Python fixture. A second
  shell call imported it via `PYTHONPATH` without reinstalling; the temporary
  wheel was absent, and the package was absent from the fresh default import
  path. Its use must be explicitly selected again on later calls.
- A saved executable script returned with mode `0600` in the next call; running
  it through `bash script.sh` worked. Executable permissions are not preserved.
- A normal `uv venv /workspace/env` command exited 0 but its output snapshot
  failed validation because it contained symbolic links. `workspace_committed`
  was false and the environment was absent in the next call. This expected
  rejection demonstrates a current constraint, not a failed new feature check.
- A detached `nohup` Python child scheduled to write a marker was stopped when
  its shell call ended. A later call waited beyond the child delay and confirmed
  that no marker appeared. Source inspection confirms descendant cleanup occurs
  before each shell result returns, without waiting for a Discord reply.

Limitations: this verifies the existing task workspace, not the proposed Simple
filesystem. It does not establish arbitrary native-package, npm, whole-venv,
read-only-mode or full-suite compatibility. No sandbox policy, grants, runtime
configuration or running service changed. The temporary fixture was removed
after runner cleanup; compact diagnostic evidence remains in the ignored audit
directory.

## Curie shell failures and disposable outcome reporting (2026-10-10)

Commit: changes based on `fb13a506d9cf7f36a39b001b7721c63abc393883`; dirty during verification.
The owner selected `feat/next_feature`, preserving the two unpublished disposable-shell commits. Subsequent rounds continue to start from updated main after the prior PR is merged.

Read-only inspection of Curie's retained jobs found that the cited job passed `-y` as a literal package spec; its corrected retry then failed during extraction with `Resource temporarily unavailable`. A fresh isolated Node install reproduced that second failure. Reducing download concurrency allowed Node installation and execution with the original sandbox limits. Sol independently found that the pinned micromamba ignores the metadata-thread environment variable; Luna missed this setting-consumption gap. The correction supplies a bundled read-only RC file explicitly and tests the effective values while an ambient workspace RC file asks for nine workers. Other inspected failures included missing optional commands and errors in model-written scripts; these are not claimed fixed. `workspace_committed: false` is expected for disposable jobs, and their ordinary nonzero exits now carry an explicit command-exit label.

Backend scope: `HORTATOR_REQUIRE_SANDBOX=1 HORTATOR_TEST_PACKAGE_NETWORK=1 uv run --frozen pytest -q tests/test_shell_pkg.py tests/test_shell_runner.py tests/test_shell_disposable.py tests/test_console.py`.
Backend result: **69 passed**, no skips, exit 0, 86.94 seconds. This includes actual public Python/zstd/Node downloads, Node execution under the default process limit, both confirmation-flag positions, repeated installation, real namespace cleanup and stored event assertions. Wrapper-only tests substitute the package-manager executable; console fixtures do not call Discord/providers. After the review correction, `HORTATOR_REQUIRE_SANDBOX=1 HORTATOR_TEST_PACKAGE_NETWORK=1 uv run --frozen pytest -q tests/test_shell_pkg.py tests/test_shell_runner.py -k 'pkg or package_thread or node_package or public_https'` passed **12 tests**, 24 deselected, no skips, exit 0, 19.85 seconds. This repeats the live package installs and adds effective configuration/ambient-config isolation checks.
Static checks: repository-wide Ruff lint/format, Bash syntax and `git diff --check` passed. Frontend format passed. Browser/full-backend suites were not rerun for this targeted backend fix. Final committed dashboard build, independent reviews and runtime checks are recorded in the ignored audit directory when completed.
Evidence: `audit/2026-10-10/curie-shell/` contains the baseline/serial/individual-setting reproduction evidence and focused test logs. No live bot command was replayed; no grant, sandbox limit, backup, provider or Discord configuration changed. No PR is published; remote CI monitoring has not started.

## Independent disposable shell (2026-10-09)

Commit: draft based on `cdccd265cf0513577f97911358d5732b1bd82eb4`; dirty during initial verification.
Backend scope: focused `tests/test_shell_disposable.py`, `tests/test_shell_runner.py`, `tests/test_agentic_runtime.py`, `tests/test_agentic_delivery.py`, `tests/test_agentic_api.py`.
Backend result: **45 passed, 1 skipped**, 2 dependency deprecation warnings, exit 0, 84.75 seconds with `HORTATOR_REQUIRE_SANDBOX=1`. The opt-in public native-package download check was skipped. A subsequent discovery/schema test and shell-only memory-reader coverage are included in the full gate below.
Ruff lint/format and `git diff --check` passed during development.
Classification: real local Bubblewrap execution, local HTTP POST receiver, isolated SQLite, mocked provider/Discord adapters. No live Discord sends, real provider calls or changes to production bot settings.

The new tests exercise curl and inline Python POST with workspace disabled; fresh files/cwd on the next command; retained logs without persistent workspace rows or file generations; timeout/cancellation/failure and restart cleanup; explicit-task persistence and missing-task rejection; current/stale grants and bot/channel/turn scope; historical and transitively paged shell evidence after the grant-version migration. Existing sandbox toolchain, limits, persistent image workflow and archival checks also ran.

Implementation commit: `5c2af5350d854193ed5f66b961fd8421eaf996ad`. Full backend collection: **2,057 passed, 1 skipped**, exit 0, 505.201 seconds. The single skip is the opt-in public native-package download; local namespace tests ran. Locked dependency install, Ruff lint/format and verification-runner self-tests passed.

The initial `./scripts/check.sh --suite full` stopped at frontend formatting (exit 1, 509.058 seconds overall), after its complete backend pass. Prettier repaired only the wrapping of the updated help text. The repository frontend format/build commands then passed (1.979/5.301 seconds). The first complete browser run had **73 passed, 1 failed** (171.553 seconds): `tests/legacy/agentic.spec.ts` still expected the removed estimated-token control from before PR #90. Its selector and saved-value assertion now verify the existing character control at 24,000 characters and absence of the removed token field. No legacy UI or product behavior changed. A second **full browser collection passed all 74 tests**, exit 0, 149.103 seconds. Frontend formatting passed again after that test repair. Backend source/tests did not change after their full pass and were not redundantly rerun. These are resolved component results, not a claim that the original all-in-one invocation exited successfully.

Evidence: `audit/2026-10-09/disposable-shell/` retains `result.json`, `frontend-recovery.json`, `browser-recovery.json`, complete logs, JUnit and the initial browser failure diagnostics. Initial source was the dirty base above; subsequent frontend checks used dirty `5c2af53` with documentation/formatting/test repairs. Independent Luna (max) and GPT-6.1 Sol (high) local reviews of `5c2af53` found no runtime regression. Luna identified stale mandatory-workspace guidance in WEB_SEARCH/OPERATIONS; Sol identified the README equivalent. All were confirmed and corrected. Settings, measured review times and the comparison are in `initial-reviews.json`; no token/cost measurements were available. No PR is published and remote CI monitoring has not started.

After verifying fixture processes exited and no files were open, removed the two exact inactive `/tmp/hortator-e2e-*` directories from these runs and generated `web/test-results` scratch. Preserved diagnostics first; `cleanup.json` records paths and sizes. No production data, backups or unrelated temporary files were removed. Live bot/provider/Discord acceptance remains an operator test; the commands above use isolated fixtures.

## Private Engram update feedback (2026-10-08)

Commit: draft `feat/engram-feedback`, based on
`212ba31d5c5e7cdaada505d3269dc28a67c2a3cf`; dirty during focused verification.
Backend scope: `test_engrams.py`, `test_engram_integration.py`,
`test_prompt_layers.py`, `test_snapshots.py`, `test_response_recovery.py`,
`test_voice_notes.py`.
Backend result: 168 passed, 2 dependency deprecation warnings, exit 0, 36.62 seconds.
Ruff lint/format and `git diff --check` passed. An earlier focused run had one
test-fixture failure: the prefix comparison froze epoch time but not the existing
runtime datetime field. Freezing both clocks corrected that test; no production
timestamp behavior changed. One initial invocation named a nonexistent prompt
test file and collected no tests; the corrected six-file selection is above.
Frontend/browser checks: not run; no UI source changed.
Classification: mocked provider/Discord integration and isolated SQLite state
checks; no new live provider calls, Discord sends or production state mutations.

Coverage includes confirmed receipts versus pending/failed/uncertain sends,
idempotent restart counting, per-bot/conversation scope, resets and old epochs,
accepted replacements clearing the count, disabled/slash/panel behavior,
provider limits/filtering/silence exclusions, tool rounds and companion
cancellation. Prompt tests verify a user-role tail reminder without changing the
preceding messages, no transcript/public leakage, and no automatic repair call.
Deployment and live model response to the reminder remain unverified at this
entry. Current model-written memory remains a complete replacement; this change
does not add automatic summarization, semantic repair or history reduction.

## On-request backup policy and full recovery capture (2026-10-08)

Commit: documentation branch `dev/backups-on-request`, based on
`5ebbc5b43c1df9a761e703d0081ca6c7fa7d879f`; dirty during documentation checks.
Backend scope/result: not run; no application code changed.
Frontend/browser tests: not run for this documentation change. The refresh build
passed and server/dashboard matched documentation commit `2ff944a65fcc`.
Validation: `git diff --check` and the one-off archival script's `bash -n` passed.
Classification: live local stopped-runtime backup and read-only Storage Box
connectivity check, not a restore test or live model/provider acceptance.

The owner's requested recovery copy is
`20261008T174139Z-requested-full-recovery`, captured from source commit
`5ebbc5b43c1df9a761e703d0081ca6c7fa7d879f`. SQLite integrity and foreign-key checks
passed; all 33 encrypted entries decrypted with the matching key; 3,357 payload
files passed SHA-256 verification. All SQLite handles closed before immutable
verification and manifest hashing; the copy contains no SQLite WAL/SHM sidecars.
The `.latest-requested` pointer identifies this verified copy. The harness was
restarted in shared Screen before remote transfer.

Archival selection: all five completed manual copies, with this newest copy
uploaded first and retained locally. All five selected paths reconciled with
five remote SHA-256 and completion receipts; all four older local sources were
removed only after source comparison and remote archive/sidecar verification.
The dashboard snapshot collection and temporary archive staging are empty.
Transfer finished at 17:47:37 UTC: 5,265,488,723 compressed bytes (4.90 GiB)
uploaded, 7.8 GiB retained locally, and 63.31 GiB available on the filesystem
(reported as 64G by `df -h`, up from approximately 42G before the new capture).
No live data was deleted. Independent PR review publication is pending at this
entry's commit; its final digest belongs to PR #93. Per-copy receipts and
`summary.json` are in
`~/.local/share/hortator-archive-runs/20261008T174420Z/`.
Capture evidence: `audit/2026-10-08/backup-on-request/backup-receipt.json`.
No actual restore, scheduled cleanup or application retention change was made.

## Frenchy TTS voice experiments (2026-10-08)

Commit: implementation on `feat/frenchy-tts`, based on
`549b72845456f1ad73ebe8ad8b6f774af9bc6efa`; dirty during focused tests.
Backend scope: focused `test_frenchy_tts.py`, `test_voice_notes.py`, `test_tts.py`,
`test_discord_dispatch.py`, `test_footer.py`.
Backend result: 87 passed, exit 0, 19.19 seconds. Ruff lint/format passed.
Frontend/browser checks: not run for this backend-only change at this stage.
Classification: mocked provider/Discord tests plus real local ffmpeg conversion.
Full collection and published-head CI are separate gates; their final evidence
and the independent Luna/Sol digest belong to the PR and ignored audit directory.

Live Mistral: current credential listed 30 presets, generated a synthetic Marie
sample, then generated from that one-shot reference. The reference call and
native preparation took 1.14 seconds and produced 3.115083 seconds of Opus/OGG.
Saved clone creation returned HTTP 403, `Custom voices require an active paid
plan.` No clone was created; saved-clone generation could not be live-tested.
The successful clone wire contract is mocked, not claimed as live acceptance.
No Discord test message was posted and no production configuration changed
during these isolated tests. Evidence: `audit/2026-10-08/frenchy-tts/`.

Tests cover independent grants/keys, invalid argument combinations, owned and
observed reference scope, revocation/deletion during preparation, one-shot voice
replacement, clone uncertainty, conversion fallback, native multipart metadata,
upload cleanup, separate text/voice receipts, late canonical echo, configuration
revocation and cancellation/timeout/definite-failure outcomes.

Initial-head full local collection: 2,031 passed, 1 skipped, exit 0, 480.69 seconds.
The skipped public package-network test is opt-in. Luna/Sol review then exposed
a companion-cancellation gap: confirmed text was left unread by the turn cursor.
The correction preserves cancellation propagation while recording the sent
answer, advancing handled input and binding its still-current Engram candidate.
The added full-Engine regression tests both ordinary and Engram turns with idle
evaluation disabled, verifying no duplicate cadence activation. Final-head
focused and complete CI evidence is recorded separately in PR #92.

Correction-focused run: 129 passed, exit 0, 26.70 seconds (`test_voice_notes`,
`test_runtime`, `test_engrams`, `test_engram_integration`, `test_response_recovery`).
Ruff lint passed. This is a focused pass, not a second full local collection.

Review follow-up scoped native companions to ordinary final answers. Explicit
`discord_send` keeps the generated OGG in its existing single file-delivery
receipt, so successful routed text cannot hide a failed companion upload. Its
status lookup also distinguishes routing destinations from ordinary voice-note
metadata. A regression exercises both boundaries. General cross-turn replay of
tool side effects is pre-existing and is not changed by this feature.
Final boundary-focused run: 63 passed, exit 0, 16.43 seconds (`test_voice_notes`,
`test_frenchy_tts`, `test_discord_dispatch`, `test_engram_integration`); Ruff passed.

## Character-based tool-result pages (2026-10-08)


- Base `72ff09fc3360f3f35815bdc7b7bd02c064a0078d`, branch
  `hotfix/character-tool-pages`. Owner authorized shared Claude Code-style
  character pages, complete saved output and normal dual-review rollout.
  The [current contract](AGENTIC_TOOLS.md#task-and-active-context-budgets)
  separates result pages, active exchanges and overall provider-context checks.
- Read-only inspection of Curie's GLM turns at 17:18–17:25 Europe/Madrid found
  successful web reads omitted before their first model exposure, repeated
  large reads, oversized batches, and document/evidence offset confusion.
  A local replay of the old limiter omitted the 18,000-character fetch at
  7,786 estimated tokens and the repeated evidence page at 7,157, against the
  6,000-token allowance. Replaying those same saved replies with the new
  character policy retains both complete 18,000-character text sections.
  No provider calls, bot settings or historical request evidence were changed.
- Focused recovery, research, validation and new character-page regressions:
  **130 passed in 24.40 s**. New cases include token-dense native web text,
  batched Unicode/escaped previews, repeated source-coordinate projection,
  whole-prompt headroom, generic results above the old destructive cutoff,
  compatibility with old bot fields, and fallback reader scope/grant revocation.
  These are synthetic transports and local integration, not live model acceptance.
- Repository Ruff lint/format and diff checks passed. Full-suite, dual-review,
  CI and deployment outcomes are recorded after completion. Ignored receipts:
  `audit/2026-10-08/character-tool-pages/`.

- Initial full local collection: **1,980 passed / three failed / one skipped**;
  initial PR CI: **1,963 passed / two failed / 19 skipped**. Inspector/search
  assertions still expected destructive truncation; the local-only failure was
  a 100-ms slash deadline racing preparation. Updated assertions reconstruct
  all saved output; the deadline test now expires the real asyncio timeout at
  the retry boundary, without depending on machine preparation speed.
- Independent review found mismatched coordinates for non-object results,
  missing dynamic-reader dispatch, plugin/source identifier collisions, lost
  HTTP metadata and unavailable final-round continuation hints. Fixes normalize
  new evidence envelopes before storage, dispatch the dynamic reader through
  the normal model path, retain HTTP diagnostics, and explicitly mark exhausted
  reads. Search's earlier 48,000-character destructive list cap is removed;
  its existing per-engine selection and input/download/field bounds remain.
- Corrected expanded suite: **165 passed in 42.92 s**. Includes real producer
  shapes, scalar/list/foreign-source envelopes, inspector read-back, 20-result
  search reconstruction, HTTP response evidence, memory/grant boundaries,
  background receipts, retries and final no-tools rounds. Full corrected-head
  gates and dual-review verdicts are recorded on [PR #90](https://github.com/donpimponnousacondom-afk/astra-council_cabinet/pull/90)
  after completion; these focused results alone do not establish readiness.

- Further delta review caught contradictory native completion flags, a zero-fit
  reference retaining unavailable document-read hints, and uncounted per-message
  overhead in the separate overall-context check. Native flags now follow the
  exposed range, unavailable references drop action hints, and the fit check
  includes request-message overhead. A valid 20-round/two-call sequence fails
  with the old estimator in an isolated shim and completes with the correction.
  The character/agentic/web-context selection passed **30 tests in 19.29 s**.

## Native audio input (2026-10-07)

- Base `7719e8102a89a7abe4ef88eefd172ede461e27bf`, branch `feat/audio-input`.
  Owner requested native voice-note/general audio through the existing CPA route,
  and explicitly chose to leave the plugin disabled for manual enablement.
  [AUDIO_INPUT.md](AUDIO_INPUT.md) defines the feature contract and limits.
- **53 focused tests passed** (35 audio + 18 snapshots) in 13.01 s, with two
  existing dependency warnings. Actual FFmpeg/ffprobe fixtures cover WAV, OGG,
  MP3, FLAC, AAC, AIFF, M4A and WebM, preserving bytes and measuring duration.
  Mocked transport/runtime tests cover native streaming/buffered request bodies,
  reference-only ledgers, disabled grants, wire revocation/corruption, actual
  discord.py voice attachment shapes, metadata-only history, deletion/edit races,
  text-only compaction with retained current-turn audio, tool rounds, failed-turn
  retry eligibility, bounded captures, joined cancellation and CLI/snapshot restore.
  Existing image/snapshot selection separately passed **60 tests** in 13.71 s.
- Three isolated **live CPA/Gemini probes** used synthetic audio and no council
  conversation, Discord send or configuration change. WAV and OGG beeps both
  returned HTTP 200 in 4.98/4.95 s; OGG correctly identified three electronic beeps,
  while WAV was misidentified as a guitar. A synthetic OGG spoken sentence was
  transcribed exactly (punctuation aside) in **2.73 s**, HTTP 200. Route:
  `CPA_proxy` / `aurorabell/gemini-3.7-flash-high`. Reported totals across all three:
  319 input and 721 output tokens, including 676 reasoning tokens. No cost was
  reported; these probes establish route acceptance and one correct speech
  transcription, not universal format/model interpretation accuracy.
- Repository Ruff lint/format and diff checks passed. Full local/remote gates,
  dual review and deployment outcomes are recorded separately when complete.
  Isolated live metadata/scripts and check logs are in ignored
  `audit/2026-10-07/03-audio-input/`; credentials and audio base64 are not logged.
- Pre-review full local `./scripts/check.sh --suite ci` passed: **1,961 tests,
  one environment-dependent public-network/package-install skip**, two existing
  dependency warnings; locked dependencies, lint, format, evidence tests and
  frontend install/format/build all passed. The run began on the uncommitted
  feature and ended after initial publication; its source snapshots are retained.
  It does not cover the later review corrections. Final-head GitHub gates remain
  required, independently of this local run.
- Sol independently found two P2 timing defects in the initial head: source
  deletion during file expansion could still send audio, and cancellation could
  outlive an unjoined wire file read. Parent reproduced **2 expected failures**,
  then added **9 failing regressions** covering deletion/removal/replacement and
  grant revocation during both file expansion and JSON encoding, plus wire-read
  cancellation. File expansion now joins on cancellation; owner-thread checks
  repeat after expansion and at the last local boundary before HTTP dispatch.
  The corrected audio/provider/failed-response-recovery selection passed
  **90 tests in 22.12 s**, including all nine regressions. No HTTP attempt is
  recorded or made when this final validation rejects a source.
- Luna's independent initial review found a third P2: an operator-selected
  system-role transcript incorrectly carried native audio in that same message.
  Parent reproduced **two failures/two passes** across the two transcript styles
  and both supported roles, using actual saved prompt edits and an endpoint
  fixture that enforces the native content schema. System-role transcript text
  now keeps its chosen role while audio follows as attributed user input.
  Initial reviews were independent: Sol uniquely found the two timing defects;
  Luna uniquely found the role mismatch. Each missed the other's initial cases.
- Luna subsequently reported a separate WebM issue after its initial digest:
  the shared extension could admit a video attachment as audio, and the first
  probe inspected only the audio stream. Parent reproduced **two failures**
  with a video MIME candidate and a real mislabelled WebM video/audio fixture.
  Candidate classification now excludes video MIME types and probing rejects
  actual video tracks while preserving embedded album-cover art in audio files.
  This was an additional post-initial finding, not retroactively added to the
  blind initial comparison.
- Final-head PR checks at `36aaf53` passed **1,952 tests / 19 skips / two warnings**;
  that head is superseded by the role/video corrections. Its separate push job
  stalled over ten minutes in dependency setup. The audio dependency step now
  has bounded network waits and a five-minute step timeout; a setup failure
  remains a failed check, never a skipped audio gate.
- After the role/video corrections, the focused audio, prompt-layer, provider,
  response-recovery and snapshot selection passed **134 tests in 33.11 s**, with
  two existing dependency warnings. Video regression uses a real tiny WebM with
  an audio track; the positive control preserves an MP3 including attached album
  art byte-for-byte. The owner reiterated that Discord voice notes are the main
  target; the intake fixture also exercises an empty-body voice-note reply to a
  bot as the human wake event, without requiring a typed mention.
- The PR run for `d1b7beb` passed **1,958 tests / 19 skips / two warnings** on
  retry, with the full gate taking **270.70 s** (pytest 259.53 s, Python install
  1.87 s, npm install 1.93 s). Its first attempt timed out while downloading
  Ubuntu packages; retry installed them in 23 s. This separates mirror delay
  from actual test time. The owner then requested pipeline optimization: remove
  duplicate feature-push/PR runs, retain PR/manual/full post-merge checks, seed
  reusable default-branch caches, and cache FFmpeg package downloads. The full
  verification command and check name are unchanged; cache-hit and final-head
  timing evidence will be recorded on the PR after the revised workflow runs.
- The first cache-enabled run (`adb27d3`) also hit the cold Azure-mirror timeout,
  before full tests or cache saving. It was not treated as a passing gate or a
  demonstrated speedup. CI now selects Ubuntu's main HTTPS archive in the runner's
  mirror list. This addresses the observed download source; signed-package
  verification, bounded installation and all checks remain mandatory.
- `504b70e` passed the complete gate (**1,958 passed / 19 skipped**) and saved
  62.8 MB of package downloads; cold audio setup took 30 s. Luna then found an
  actual APT root-download fallback warning caused by the cache's runner-home
  path. Sol supplied a correction matching APT's normal ownership layout:
  a dedicated traversable `/tmp` cache with `_apt`-owned 0700 `partial/`.
  The cache namespace was bumped; no existing home permissions are widened.
  This is a later CI finding, separate from the initial blind application review.

## One-use incomplete-response diagnostics (2026-10-07)

- Base `ac09e2c70641ac3e70d5e741ff40fcbebc66f83c`, branch
  `feat/one-use-failed-response-recovery`. The owner authorized returning a bot's
  own failed draft and retained reasoning once, as an automatic user-role tail.
  [RESPONSE_RECOVERY.md](RESPONSE_RECOVERY.md) defines eligibility, limits and
  the narrow private-diagnostic exception.
- **174 focused tests passed** in 40.50 s, with two existing dependency warnings:
  recovery, runtime, diagnostics, streaming, resets, Engram integration and
  snapshots. New cases cover filtered/length-limited output, broken streams,
  incomplete calls, raw Engram drafts, retries, bot/channel isolation, restart,
  reset, token fitting, oversized captures, unavailable readers, current secret
  redaction and cancellation/local failure before an HTTP attempt. The earlier
  successful attempt in a failed retry group is never substituted; only failed
  attempts of the same completion can supply a missing final-attempt capture.
- Sol's independent review found that cancelling a retry during local preparation
  skipped the earlier attempt's retained fragments. Parent regressions reproduced
  both cancellation and local serialization failure (**2 failed, 1 passed** before
  the correction). Staging now recognizes an earlier HTTP attempt within that same
  completion, retaining final-error identity while recovering its earlier capture.
  A completion that never reached HTTP still preserves an older unoffered note.
- Luna independently found that a connection-pool timeout could consume the old
  note before sending anything. Parent tests reproduced pool/connect failures and
  repeated unsent retries (**4 failed, 4 passed** before correction). Only proven
  pre-send failures restore a note consumed by that attempt; read/write uncertainty
  and previously sent attempts remain consumed. The metadata-only `.not_sent`
  receipt corrects the earlier attempt-start `.offered` event.
- These are isolated fixtures and mocked transport, not live provider or Discord
  validation. A read-only production metadata check confirmed Curie's latest
  filtered request retained 1,517 reasoning characters and 60 content characters;
  no production transcript, credentials, settings or memory were changed.
- Repository-wide Ruff lint/format and diff checks passed before publication.
  Both independent reviews and final-head CI remain merge gates. Focused logs and
  content-free live capture metadata are retained under ignored
  `audit/2026-10-07/02-response-recovery/`.

## Lossless memory replies and native paging (2026-10-06)

- Base `837f4d830792425ba73b1d6fde6ce4e019283850`, branch
  `hotfix/memory-result-pagination`. The owner approved pagination and exact-key
  reads after discussing the older 60,000-character reply fallback. The new
  regression selection stopped after **3 expected failures** on the old code:
  oversized channel/global results were shortened, and channel reads ignored keys.
- Both memory tools now retain oversized replies intact before returning a
  bounded first page, expose native `read_result` and prefer it when recovering
  omitted results. Exact-key reads select one note without changing total budget
  accounting. Existing source scope/grant checks, owner APIs, stored notes,
  Engram configuration and compaction policy are preserved.
- **181 focused tests passed** in 57.63 s, with two dependency deprecation
  warnings, no failures/skips: memory pagination/recovery, global memory and
  integration, tool feedback, web-tool context, agentic runtime and inspector.
  The final pagination-only rerun passed **23 tests** in 5.30 s, strengthening
  scope checks using another bot that actually has the reader grant and
  exercising the owner service entry point.
- Coverage reconstructs every character of large Unicode/escaped replies,
  preserves the original snapshot across later note edits, checks key filtering,
  budget warnings, maximum-length pages, invalid arguments, transitive revoked
  source grants and cross-bot/channel/turn denials. Runtime fixtures recover
  omitted notes with only the native memory grant and report exhausted rounds
  honestly. These use isolated data and mocked model transport; no live provider
  request, production note edit or forced compaction was performed.
- Repository-wide Ruff lint/format and diff checks passed. Full CI and independent
  Luna/Sol review remain publication gates. Evidence is in ignored
  `audit/2026-10-06/05-memory-pagination/`.
- Both initial independent reviews found no actionable code defects. Luna
  identified an outdated operation table in GLOBAL_MEMORY; the parent confirmed
  and updated the complete field table. Sol's initial review missed that wording.
  The follow-up is documentation only; final-head reviews and CI remain required.

## New-record editors without randomUUID (2026-10-06)

- Base `b0f9f10c81173b775b78419f9595809d0589e78f`, branch
  `hotfix/dashboard-http-record-ids`. The modern editor called `randomUUID`
  during draft initialization, crashing before any save on browsers where that
  API is unavailable. The [Web Crypto interface](https://w3c.github.io/webcrypto/#crypto-interface)
  restricts `randomUUID` to secure contexts; `getRandomValues` has no such
  restriction. Editable ID suggestions now retain their prefix and eight random
  hexadecimal characters using `getRandomValues`. Frozen legacy code is unchanged.
- Both new browser regressions failed against the previous production bundle,
  with the reported `crypto.randomUUID is not a function` exception captured
  in traces. With the patched bundle, **23 browser tests passed** in 58.8 s:
  record creation, prompt controls, prompt inspector and workbench coverage.
  Every new-record editor opens with `randomUUID` disabled; two Engram instruction
  prompts save under generated IDs and read back through the fixture API.
- These checks used the repository's isolated Playwright server and fake
  credentials, not production records or model calls. Loopback is a secure
  context, so the tests explicitly remove `randomUUID` to reproduce its absence.
  TypeScript/Vite build, frontend format check and `git diff --check` passed.
  The test build used an ignored audit directory, leaving the live bundle intact.
- Evidence: ignored `audit/2026-10-06/04-dashboard-http-ids/`, including
  before/after logs and the original failing browser traces. Full CI and
  independent Luna/Sol review remain publication gates. No bot configuration,
  memory, compaction or runtime restart was part of these local checks.

## Explicit reader tools for omitted memory results (2026-10-06)

- Base `92ccccec66e13f39f63fa2a0c51ba18f69bdcab9`, branch
  `hotfix/tool-result-reader-guidance`. Read-only production evidence showed
  successful global-memory reads followed by unsupported `global_memory.read_result`
  calls at 18:36 and 19:01 Europe/Madrid. Working-set references carried paging
  arguments without an explicit reader name. All 17 preceding writes succeeded.
- The runtime now supplies the current round's advertised tools to the detached
  working-set calculation. Omitted results name an existing reader plus numeric
  arguments, keep native inspection selectors and source/page offsets, and refresh
  carried references or report that no reader remains. Memory operations and
  original source/scope/grant checks are unchanged.
- **87 focused tests passed**, exit 0, in 43.69 s; two dependency deprecation
  warnings, no skips. Selection: memory-result recovery, web-tool context,
  council inspector, agentic runtime, background receipts, global memory and
  global-memory integration. Repository-wide Ruff lint/format and diff checks
  passed. These are isolated fixtures and mocked model transport, not live
  provider acceptance. The new runtime cases follow every returned page through
  the actual registry and reconstruct all notes without network fetching.
- An initial regression run caught removal of background-job continuation
  offsets; restricting selector changes to shared evidence handles fixed it.
  Test setup also needed the existing shell workspace dependency and trusted
  Hortator scope for inspector coverage. No production grants changed.
- Full CI and independent Luna/Sol review remain publication gates. Evidence:
  ignored `audit/2026-10-06/03-memory-result-recovery/focused.txt`. No runtime
  restart, memory edit, Engram change or forced compaction during these checks.

## Exclamation punctuation versus command intake (2026-10-06)

- Base `6f2d0b9aa50c8735f43eb49604808599e1c15ef3`, branch
  `hotfix/discord-punctuation-intake`; dirty source for local checks.
- Reproduced the missing-message symptom offline through the real receive path:
  repeated leading `!` returned before storage/addressing. Per-bot attention
  claims remained independent. Read-only production turn metadata showed Loki
  answering while Curie was generating; no raw pre-filter packet receipt was
  available to prove delivery of the individual missing message.
- Before the patch, the new regression file reported **16 failed, 32 passed**
  in 10.33 s; the failures were the expected punctuation-input cases. After the
  patch, **162 focused tests passed**, exit 0, in 28.63 s: command-prefix,
  Discord intake, addressing, security, version and footer coverage. Two
  dependency deprecation warnings were reported, no failures/skips.
- Coverage includes actual receive/command dispatch for both council and
  Hortator, repeated/wrapped punctuation, reply wake-ups, historical replay,
  bare/spaced prefixes, aliases, unknown-command errors, punctuation in command
  arguments, exact-owner/control-channel gates and existing stop/start controls.
  Ruff lint/format and `git diff --check` passed, exit 0.
- Luna's initial independent review found that a closing exclamation followed
  by a comma or period (`!hello!,`, `!hello!.`) was still dropped; Sol's initial
  review missed that boundary. The parent reproduced it through actual receive.
  Simplified classification to treat any additional `!` in the first word as
  prose and added both suffix cases for both roles/live and historical input.
  The same focused selection then passed **170 tests**, exit 0, in 30.26 s,
  with two dependency warnings and no failures/skips. Ruff lint/format and
  diff checks passed again. Both reviewers receive this disclosed delta for
  final-head review; no independent-discovery claim for the follow-up.
- These checks use isolated fixture data and mocked Discord replies, with no
  live provider/Discord invocation, configuration edits or scheduler changes.
  Full CI and independent Luna/Sol final-head reviews remain separate gates.
  Local evidence is in ignored `audit/2026-10-06/01-loki-missing-message/`.

## Requested model in late prompt data (2026-10-05)

- Base `9b692fa008bbc0a6c19aa3e6bb29d1247529be94`, branch
  `feat/model-runtime-identity`; dirty source for local checks.
- Owner expanded the final scope to uppercase double braces for every prompt
  field, sharing the footer's parser/name normalization while preserving existing
  single-brace fields. After that change, **185 focused backend tests passed**
  in two disjoint runs: 123 (16.20 s) for model identity, prompt layers, Engram,
  footer and footer tokens; 62 (11.14 s) for context responsiveness, compaction
  limits and slash commands. Both exited 0. Tests cover uppercase/whitespace
  transcript, retained-summary and Engram-state tokens through their actual
  coverage checks, alongside legacy spellings and literal nested data.
- Final-scope Ruff lint/format and frontend formatting/build passed (exit 0).
  Both isolated prompt-controls/inspector browser tests passed together
  (**2 passed, 11.9 s**, exit 0), including uppercase source references and
  draft preservation. No full-suite local or live provider claim is implied.
- Both reviewers independently found that the inspector's empty-source status
  still used a single-brace matcher. Shared the frontend matcher/name helper
  between availability and inspection; blank uppercase personality/tail wrappers
  now show Empty and become Eligible when populated. Production build passed;
  the extended inspector browser case passed (one test, 5.7 s, exit 0).
- **131 focused backend tests passed**, exit 0, in 22.20 s: model identity,
  prompt layers, context responsiveness, compaction limits, slash commands,
  footer and footer tokens. New cases trace ordinary/slash/panel request bodies,
  request ledger, dynamic facts and footer across both transcript formats and
  changing captured profiles. Earlier message prefixes compare equal; unknown
  placeholders and braces inside substituted data remain literal. Layer
  switches and custom runtime templates retain control.
- Luna's independent review found unintended single-brace `{model}` expansion;
  the parent also reproduced `{MODEL}` expansion. Kept the lowercase fact out
  of substitution data and reserved the new substitution for `{{MODEL}}`.
  Extended actual dynamic/custom-template regressions and reran the same
  **131 focused cases: passed**, exit 0, 21.32 s. Sol's initial review missed
  this case; both reviewers receive the disclosed fix for final-head review.
- Ruff lint/format, frontend formatting and production build passed (exit 0;
  command durations not separately recorded). Prompt-controls browser regression
  passed in the initial two-test run. The added inspector assertion initially
  used the wrong existing accessible region name; corrected the test locator,
  then the inspector passed (one test, 4.4 s total). Failure diagnostics retained
  under `audit/2026-10-05/01-model-identity/initial-browser-failure/`.
- Backend HTTP is mocked; browser tests use isolated seeded data on port 18000.
  No live provider/Discord invocation or cache-hit measurement is claimed.
  Full backend CI and independent Luna/Sol final-head reviews gate publication
  readiness separately; local focused checks are not a full-suite pass.
- No live provider/profile, image-grant, memory, compaction-setting or Loki
  prompt changes. Compaction templates accept the alternate placeholder spelling
  while retaining their coverage checks and checkpoint semantics.
  The planned owner-authorized Curie deployment edit only replaces its existing
  `{model}` token with `{{MODEL}}`, using the current record revision.

## On-request Storage Box archival (2026-10-03)

- Completed the owner-selected move of **13 older backup/snapshot directories**,
  retaining the two newest manual backups overall and the `.latest-requested`
  target. Selected local allocation was **32.19 GiB**; compressed archive payloads
  totalled **4.53 GiB**. All 13 remote archive/sidecar checks passed, all 13 had
  verification and completion receipts, selected local sources were removed,
  and temporary staging was empty at final reconciliation.
- Each source was compared with its archive before and after transfer; remote
  SHA-256 was computed on the Storage Box before local deletion. This establishes
  copy integrity, not a live application restore test. No runtime restart,
  application/configuration change or recurring archive job was introduced.
- The initial run processed one copy because direct SSH consumed the shell
  loop's worklist on stdin. An isolated two-item reproduction confirmed the
  correction: dedicated worklist descriptor, `ssh -n` for direct checksum calls,
  and an actual completion-count check. The remaining 12 copies completed in
  an explicit continuation. Both initial independent operational reviews missed
  this defect; both reviewed the correction, and the review skill was updated.
- Private evidence: `audit/2026-10-03/01-storagebox-archive/REPORT.md` and
  `~/.local/share/hortator-archive-runs/20261002T224104Z/`. Current procedure:
  [on-request archival](OPERATIONS.md#on-request-storage-box-archival).

## Dumb Search partial-result recovery (2026-10-02)

- Base: `5df126fc61693c7c78198f51deec85caf67291b8`, branch
  `hotfix/dumb-search-partial-results`; working tree dirty for the local checks.
- **210 focused tests passed**, exit 0, in 38.58 s across `test_dumb_search`,
  `test_web_search`, `test_ollama_search`, `test_http_evidence`,
  `test_web_tool_context`, `test_plugins`, `test_tool_feedback`,
  `test_plugin_hooks` and `test_concurrency`. Ruff lint and formatting passed
  across `hortator`, `tests` and `scripts`; diff whitespace checks passed.
- Regression cases exercise userinfo URL rejection alongside usable rows,
  explicit all-invalid failures, unchanged nullable fields, malformed row/field
  isolation, count/excerpt limits, warning-level completion, upstream usage and
  warnings, raw-response rereads and diagnostics on oversized paged results.
  HTTP is mocked; this does not claim a live Discord turn or new provider test.
- Read-only offline replay of Loki's two saved HTTP-200 failures (13,094 and
  13,268 bytes) now retains two usable rows and reports three rejected URLs from
  each. His subsequent successful response still yields all five rows. No paid
  searches, credential reads or live database/configuration writes were needed.
- No UI, URL-validation policy, provider request, deadline/cancellation or
  runtime configuration changes. Frontend/browser checks were not run locally
  for this backend fix. Full CI and independent Luna/Sol reviews must certify
  the published head before merge; see the PR and ignored evidence folder
  `audit/2026-10-02/04-dumb-search-partial-results/` for those later outcomes.

## Dumb Search / Parallel Fast experiment (2026-10-02)

- Based on `0af25a535d02aa7a7fc627851cde27f735546c5f`, branch
  `feat/dumb-search`. Evidence below is from the working implementation;
  published-head CI and independent reviews certify the PR separately.
- Focused backend: **105 passed** in 25.00 s across the new adapter, existing
  Brave/DDG/Ollama search, HTTP evidence and plugin hooks. Ruff lint/format passed.
  New cases exercise exact Fast payload/key routing, configuration precedence,
  disabled defaults, discovery and validation without HTTP, nullable provider
  fields, full excerpt preservation/paging, empty/malformed/non-2xx/oversized
  responses, deadline/cancellation, origin-grant and turn isolation, and original
  response inspection in the console. These cases use isolated mocked HTTP.
- **24 authorized live searches**, through the real adapter/registry in temporary
  isolated storage, all returned HTTP 200; 23 returned nonempty results, one
  returned an empty list. They yielded 100 result rows and 170,470 excerpt
  characters, with no local clipping. Each reported one `sku_search` usage unit.
  Median 726 ms, nearest-rank p95 1,476 ms, observed range 451–1,776 ms. The
  published Fast price estimates **$0.024** for these calls; the response did not
  report dollars and account billing/credits were not independently verified.
- Useful primary technical sources appeared for Python, SQLite, Ollama, Discord
  and Svelte. Restricting an initially empty Python query to its domain instead
  of a version path recovered relevant documentation, but not only that version.
  Time-specific news returned older pages; two invented identifiers returned
  irrelevant matches. A successful transport is not a quality score. No controlled
  provider comparison, exhaustive relevance benchmark or live Discord bot turn
  is claimed. Median returned excerpt text was 7,984 characters: the bot's model
  still pays to read this context.
- No live bot grants, search defaults, generation settings, prompts or retained
  contexts were changed for these probes. The owner saved the temporary disabled
  provider credential in the dashboard. Deployment will transfer it to the plugin
  and remove that staging provider, leaving activation to the owner.
- Full backend/remote CI, independent Luna/Sol review, deployment and detailed
  live-query evidence are recorded with the PR and ignored
  `audit/2026-10-02/02-dumb-search/`. No frontend source or dependency was changed.
- Review follow-up: Sol identified lost partial HTTP evidence when the total
  local deadline interrupted a received body. A reproduction failed for both
  deadline and owner cancellation before the fix. The new adapter now uses a
  synchronous capture callback before stream cleanup, retaining status/headers/
  bytes while preserving cancellation. **114 focused tests passed** in 27.10 s,
  including those two regressions, read interruption and unchanged existing search
  behavior. The callback is optional; existing engine callers remain unchanged.
- Further delta review found that cancellation also needed to expose the saved
  handle to console **T**, and that a diagnostic-write failure must preserve the
  original cancellation. Both are corrected and exercised through actual registry
  events/console inspection and an injected capture failure. **125 focused tests
  passed** in 28.59 s including concurrency checks. The initial implementation's
  full local backend run separately passed **1,719 tests, 1 opt-in skip** in
  466.11 s with two dependency deprecation warnings; final-head full CI remains
  the authority for the review deltas.

## Effective search-default guidance (2026-10-01)

- Based on `86c659273d6d8dca188b4d6f62c6a88f253ed9cd`, branch
  `hotfix/search-default-guidance`; evidence collected on the working patch.
- Focused backend: **133 passed** in 22.10 s across search guidance, Brave/DDG,
  Ollama, shared tool feedback, registry and plugin hooks. Ruff lint/format passed
  for changed Python files. These are isolated fixtures and mocked HTTP endpoints,
  not live provider requests or a full-suite claim.
- New cases compare advertised schema/defaults and empty/invalid/JSON-error help
  with actual query-only routing, including built-in defaults, global selection,
  bot engine/count overrides and other-bot isolation. They execute the advertised
  help example, check no help-time network/credential reads, preserve every engine
  choice, and validate search/read-result examples against their real schema.
- No frontend source, persisted prompt/configuration, engine routing behavior,
  provider or compaction logic changed. The owner reported successful first live
  compaction after the conversation-format rollout while this patch was being
  tested; this is owner-reported acceptance, not a new agent-run compaction test.
- This focused evidence does not certify a final published head. Consult the PR
  and ignored `audit/2026-10-01/05-search-default-guidance/` for the latest CI,
  independent Luna/Sol review and deployment status.

## Dashboard reporting responsiveness (2026-10-01)

- Base: `9a2d5f917a83fac02376c3061776021cba2e4b90`; implementation branch
  `hotfix/dashboard-event-loop`. Evidence below was collected on the working
  patch; CI certifies the published head independently.
- Focused backend: reporting, context responsiveness, concurrency, snapshots and
  pricing — **58 passed**, exit 0 (9.19 s). Coverage includes old-row metadata
  backfill, preserved full evidence, read-only connections, bounded admission,
  repeated cancellation and joining actual worker completion. A subsequent
  consistency test covers concurrent writer/read-transaction isolation.
- Focused browser checks — **2 passed**, exit 0 (10.4 s): overview requests only
  summaries, detailed tabs fetch full evidence, unchanged completed turns do not
  repeat full downloads, and omitted events fetch their complete payload.
- Synthetic SQLite benchmark: 200 requests with 1,050,087-byte contexts; median
  configuration grouping 490.67 ms before / 0.185 ms after, equal results. Complete
  statistics 1.99 ms. One event response fell from 1,050,268 to 202 bytes in
  summary mode; persisted full data remains retrievable. These timings describe
  this fixture/host, not a universal latency guarantee or live Discord test.
- Full repository gate and remote checks are recorded in the PR and ignored
  `audit/2026-10-01/04-dashboard-performance/` evidence. The benchmark and local
  checks used isolated fixtures; no model requests or production configuration
  changes were made to obtain them. Earlier event-loop diagnostics identify the
  statistics query, but do not establish the full cause of the historic 27.8 s
  preparation pause.
- Follow-up reporting/concurrency checks: **19 passed**, exit 0 (3.83 s), including
  in-progress private diagnostic versioning and clean SSE closure on admission
  pressure. These refine the implementation without changing persisted evidence.
- The local full gate passed: **1,684 backend tests passed, 1 skipped**, all
  lint/format/build and verification-runner checks passed, and **70 browser tests
  passed**. Backend collection preceded the two follow-up reporting cases above;
  this is working-patch evidence, not an exact final-head full-suite claim.
- Independent Luna review found a transient full-event fetch failure left its
  inspector displaying a loading state. The follow-up provides an explicit error
  and Retry action. The updated focused browser suite passed **3 tests** (10.8 s),
  including a 503 response followed by successful retry; TypeScript/Vite passed.
- Deployment requires a verified pre-migration backup. Owner-approved deletion
  of the separately inventoried pre-September-17 backups happens only after that
  recovery point is complete; it is separate from live-history retention.

## Document-site postmortem feedback (2026-09-30)

```text
Commit: based on 6e9b7022e0410edbc13b13f60d884b12b68fee0d; working patch, dirty at start/end: true/true
Backend scope: focused: tests/test_documents.py tests/test_document_editing.py tests/test_document_config.py tests/test_tool_feedback.py tests/test_publishing.py tests/test_publishing_receiver.py tests/test_publishing_integration.py
Backend result: 207 passed; exit 0; 25.43 seconds
Frontend format/build: not run (unchanged)
Browser tests: not run
Evidence: ignored audit/2026-09-30/01-document-site-coaching/postmortem-checks.json
Classification: synthetic inputs, local integration and mocked delivery
Live checks: none
Limitations: not full-suite/CI or live model acceptance; model's retrospective report is feedback, not authoritative API evidence
```

- The owner relayed Loki's interpretation that create should atomically write
  HTML, that resume/write required a revision, and that publish was always
  necessary. Source/schema inspection confirmed only the first as the original
  silent-ignore hazard. Revised guidance explicitly distinguishes optional
  resume, recommended write revision checks and automatic/manual publication.
- Collision errors now include actual revision, file count and homepage presence.
  Tests cover empty and populated collisions without overwriting data, and
  reject misplaced revision fields before handler execution. No authorization,
  redaction, remote-delivery or saved bot configuration changed.
- Ruff lint/format and diff checks passed. The previous local head `6e9b702`
  received independent Luna/max review with no actionable findings; this
  follow-up requires its own review. No publication or deployment is claimed.

## Document-site coaching and owner security-policy record (2026-09-30)

```text
Commit: based on bd831ac44277fbdfe5f6dd2a06f067a43e15a4d1; working patch, dirty at start/end: true/true
Backend scope: focused: tests/test_documents.py tests/test_document_editing.py tests/test_document_config.py tests/test_tool_feedback.py tests/test_publishing.py tests/test_publishing_receiver.py tests/test_publishing_integration.py
Backend result: 201 passed; exit 0; 28.87 seconds
Frontend format/build: not run (no frontend changes)
Browser tests: not run
Evidence: ignored audit/2026-09-30/01-document-site-coaching/local-checks.json
Classification: synthetic tool inputs, local document integration, mocked SSH delivery and local receiver fixtures
Live checks: diagnostic-only public HTTPS GETs before implementation; no model calls or deployment
Limitations: focused selection, not a full-suite or CI pass; no live model acceptance of the revised wording
```

- Ruff lint/format and Git diff whitespace checks passed. Regression coverage
  rejects file fields on create/start/edit through the actual registry before
  handler execution; validates missing/colliding slug recovery hints; and follows
  empty site → delivered CSS-only revision → saved and delivered homepage.
- Before the patch, Loki's dossier CSS returned HTTP 200, 6,518 bytes, matching
  its immutable local SHA-256; its directory returned 404 without `index.html`.
  All five recorded publications in the six-hour diagnostic window had delivery
  receipts. No queue rows, sites, configuration or live process were changed.
- On the owner's later explicit inspection request, current publisher source
  and its reachable committed history showed no equivalent content-based
  credential tripwire. The shared `Vault.redact` Bearer heuristic was present
  in initial commit `81c4686` (2026-09-07), preceding remote publishing `294a164`
  (2026-09-08). An isolated evaluation of that source regexp preserved both
  variable-reference forms above and redacted `Bearer EXAMPLE_TOKEN`. No actual
  credentials were read, and no redaction policy was changed. This does not
  establish the origin of the other project's scanner.
- The owner-policy documentation commit `bd831ac` received independent GPT-6
  Luna/max review with no actionable findings. Application-patch review is
  separate; no remote CI or deployment is claimed by this entry.

## Ollama direct web-search adapter (2026-09-28)

- Focused existing search/plugin/HTTP-evidence/hook suites: **61 passed**.
- New Ollama suite: **21 passed**, covering credential isolation, unchanged
  Auto/Both behavior, bounded and malformed responses, HTTP errors, redirects,
  cancellation, full evidence rereads and provider-reference validation.
- Dashboard build, Ruff check and focused Playwright search settings test passed
  (**1 browser test**). Browser/adapter fixtures do not establish live Discord use.
- Authorized live probes used the stored Ollama account key with an isolated
  temporary registry/database, never the live bot runner. Final two queries
  returned HTTP 200 with three and five results in **612.0 / 770.4 ms**. Complete
  evidence was recovered across two/eight pages. No model generation was invoked.
- Private probe script and redacted results: ignored
  `audit/2026-09-28/01-ollama-search/`. Initial diagnostic script assumptions about
  the paged-read shape were corrected; final reads follow `next` until complete.
- Full local gate on clean `c5fbd8c`: **1,660 backend tests passed, one intentional
  public-network opt-in skip; 68 browser tests passed**. Ruff, formatting, verifier
  self-tests and build passed. Evidence: ignored
  `audit/2026-09-28/01-ollama-search/full-check.log` and `full-check-result.json`.
- The first run exhausted shared `/tmp`; a disk-backed TMPDIR attempt hit the
  agentic fixture's temporary-path guard. The successful full run used
  `PYTEST_ADDOPTS='-o tmp_path_retention_policy=failed' ./scripts/check.sh`, now
  the project default. Assertions and collection were unchanged. Failure logs
  were retained; inactive project scratch was cleaned under owner authorization.
- Both original-head CI checks passed. Independent GPT-6 Luna at max reasoning
  found no correctness/security blockers; provider-picker filtering was optional
  polish. Final-head CI/review and deployment outcomes are recorded in the PR
  digest. No claim of live bot acceptance or unlimited subscription allowance
  follows from these probes.

## Context audit remediation and complete regression gate (2026-09-26)

```text
Commit: 2f55dbe2f4caebe95384495b3553526e423748c3; dirty at start/end: false/false
Backend scope: full collection
Backend result: 1635 passed, 0 failed, 0 errors, 1 skipped; exit 0; command 353.393 seconds
Frontend format/build: passed; exits 0/0; durations 1.854/5.375 seconds
Browser tests: 67 passed; full Playwright collection; command 124.794 seconds
Evidence: test-results/verification/result.json; /tmp/context-audit-remediation-full-check.log; preserved in ignored audit/2026-09-26/04-remediation/evidence/
Classification: mocked Discord/provider adapters, local integration, isolated browser fixtures and offline transcript-token measurement
Live checks: read-only saved-request replay; no provider call or Discord delivery
Limitations: public HTTPS/package-install test skipped by opt-in policy; no live attribution/recall, billing or latency acceptance
```

- The complete gate passed in 487.123 seconds, including locked dependencies,
  Ruff/format, runner self-tests, backend collection, frontend build and browsers.
  No source changed during the run. Two existing dependency deprecation warnings
  remain informational. Focused transcript/intake/compaction and Engram suites
  also passed (19 and 49 tests respectively).
- The external review, "Not losing things like tears in the rain", identified
  omissions in the optional readable format. Fixes preserve unresolved-reply
  status from actual intake records, image failure reasons, external bot/webhook
  identity and routed delivery attribution. Participant legends identify the
  viewer and verified owner without granting authority from display names.
  Displayed line separators/controls normalize before quoting; raw records remain
  unchanged. Resized-image display omits only the redundant original hash.
- Conversation compaction instructions and the fixed renderer legend require
  durable names/IDs, relevant prior facts and recipient attribution. Tests exercise
  multiple batches whose temporary participant labels change meaning. Engram's
  fixed protocol repeats the durable-identity rule even under edited defaults or
  per-bot overrides; this guidance is not a semantic model-output guarantee.
- The subsequent Luna review at `fad68b0` found one remaining attribution gap:
  reply-only external bot/webhook authors lost their type when the parent was
  outside the selected batch. Four actual intake regressions reproduced the
  missing field. Stored and fetched reply references now retain authenticated
  author kind and the renderer carries it into participant labels. The follow-up
  transcript/addressing/clean-slate collection passed **63 tests** in 14.22 seconds;
  Ruff/format and diff checks passed. This follow-up postdates the complete gate
  above, so that gate is not claimed as evidence for this later code. Final-head
  CI and independent delta review must pass before merge.
- Revised offline cl100k_base transcript counts are 11,049 → 5,204 (52.9%),
  270,352 → 97,113 (64.1%), and 246,974 → 84,170 (65.9%). Other prompt layers,
  tools and provider tokenization are excluded. Existing calibration population
  and rejected-compaction retry/cost policy remain separate measured follow-ups;
  checkpoints and accepted-summary safeguards are unchanged.
- The owner lifted the audit hold and authorized PR review/merge and deployment.
  Structured transcripts remain the default and Engram remains independently
  disabled; this authorization does not enable experiments or rewrite live bot
  configuration/context. A future Engram trial requires an empty separate bot
  scope, no other memory grants and explicit reduction, with all uncovered input
  retained. Conversation input must remain enabled.
- [PR #71](https://github.com/donpimponnousacondom-afk/astra-council_cabinet/pull/71)
  is the publication location for hosted checks and the independent review digest.
  Both hosted checks
  passed at the application commit above; later-head review/checks must be
  verified before merge. The local reviewer skill now requires actual producer
  shapes and independent generation/compaction/state prompt paths after the
  earlier review missed those cases. Its structure validation passed. The ignored
  audit response records every finding, disposition and remaining trial question;
  final merge/backup/deployment receipts belong alongside it, not in speculative
  readiness claims here.

## Opt-in conversation text and Engram memory (2026-09-26)

```text
Commit: 2b7afcc4d4d1e0d0cefcb734b5e8a3a1a09c1991; gate started at 5fc3b2fe8d627f29383b4c9339769c2fdcfdc161 with the completed changes uncommitted; dirty at start/end: true/false
Backend scope: full collection
Backend result: 1621 passed, 0 failed, 0 errors, 1 skipped; exit 0; command 371.799 seconds
Frontend format/build: passed; exits 0/0; durations 2.617/5.497 seconds
Browser tests: 67 passed; full Playwright collection; command 128.802 seconds
Evidence: test-results/verification/result.json; /tmp/conversation-context-engrams-check.log; archived under ignored audit/2026-09-26/01-context-compaction-brief/evidence/
Classification: mocked Discord/provider adapters, local integration and isolated browser fixtures; offline text-token measurement
Live checks: read-only selected saved requests and configuration fingerprints; no provider call or Discord delivery
Limitations: public HTTPS/package-install test skipped by opt-in policy; no model recall, billed savings or latency acceptance; deployment held for external audit
```

- Full gate duration was 510.939 seconds, including Ruff/format, verification-runner
  self-tests, backend collection, locked frontend install/build and browser tests.
  Application files did not change during the gate: the completed working tree
  was committed while tests ran. This is not a clean-start run at the final SHA.
  Two existing dependency deprecation warnings remain informational.
- Structured input remains the default. New coverage checks saved defaults,
  duplicate/spoofed names, addressing, unresolved/external reply references,
  attachment visibility and actual generation/compaction rendering, including
  selected-format batch budgets and explicit template overrides. Complete source
  records and current-turn image selection are retained.
- Engram checks cover bounded MEM/FACTS parsing, malformed/incomplete/quoted
  delimiters, private output suppression, confirmed-delivery state commit,
  cancellation/uncertainty, revision/reset/config guards, recovery, owner auth/CSRF,
  independent bot/channel scope, slash exclusion and selective snapshot invalidation.
  Retention tests preserve all uncovered input and prior summaries until covered;
  unfittable input fails without silently advancing a checkpoint.
- Three new browser scenarios cover conversation selection/inspection, inherited
  plugin limits with separate history-reduction controls, and owner state/reset
  scope and confirmation. Screenshots of the conversation editor and Engram
  overrides were visually inspected; these are isolated fixtures, not the live
  council configuration.
- Offline cl100k_base comparisons of saved transcript text measured 11,049 → 5,185
  tokens for 24 generation messages (53.1%), 270,352 → 97,080 for 1,002 generation
  messages (64.1%), and 246,974 → 84,124 for 907 compaction messages (65.9%). These
  exclude other prompt layers/tool schemas and do not establish provider billing,
  latency, attribution quality or memory recall. Per-field counts are not additive
  whole-request costs. The larger saved provider input was not all metadata.
- The owner requested the independent audit "Not losing things like tears in the
  rain" before rollout. Its ignored, dated brief pins the implementation and
  preserves test/measurement evidence. Context/compaction implementation and
  deployment remain frozen pending that review. No live bot configuration, prompt,
  memory or context was edited, and the backend was not restarted. Frontend checks
  rebuilt checkout assets; that alone is not a matched runtime deployment. No new
  branch was pushed and no hosted CI/readiness claim is made here.

## Independent PR-review workflow setup (2026-09-26)

```text
Commit: df322f7f79db186db329b14156ae82469d244161 plus workflow documentation; dirty at start/end: true/true
Backend scope: not run; application and test sources unchanged by this setup
Backend result: not run
Frontend format/build: not run; no frontend changes
Browser tests: not run
Evidence: local skill quick_validate.py exit 0; git diff --check exit 0; PR #70 review/check digest
Classification: workflow/skill validation and read-only GitHub inspection
Live checks: none; runtime and bot configuration untouched
Limitations: skill validation checks structure, not review quality; one review cannot establish recurring model performance
```

- Installed the local `council-pr-babysitter` skill and recorded the standing
  delegation rule in AGENTS and OPERATIONS. Reviewer selection and its full brief
  live in the skill; this does not install a council bot plugin or change grants.
- Launched the owner's requested `gpt-6-luna` reviewer at `max` reasoning with
  explicit user scope, pinned base/head, evidence limits and a read-only role.
  The parent validates findings and owns any edits and GitHub comments. Published
  digests identify the reviewed SHA; old checks cannot certify a newer head.
- [PR #70](https://github.com/donpimponnousacondom-afk/astra-council_cabinet/pull/70)
  holds the review outcome and current hosted-check links. Before this setup,
  its `df322f7` head had both required checks passing. That observation does not
  claim the later documentation head has passed, or that review guarantees no bugs.

## Prompt-layer inspector and assembly order (2026-09-26)

```text
Commit: 065d602ec080ec6f6e473bb35fcfd773d667c777 plus feat/prompt-layer-inspector changes; dirty at start/end: true/true
Backend scope: full collection
Backend result: 1545 passed, 0 failed, 0 errors, 1 skipped; exit 0; command 364.549 seconds
Frontend format/build: passed; exits 0/0; durations 1.892/5.482 seconds
Browser tests: 64 passed; full Playwright collection; command 125.366 seconds
Evidence: test-results/verification/result.json; /tmp/prompt-layer-inspector-full-check.log
Classification: mocked Discord/provider adapters plus local integration and browser fixtures
Live checks: read-only Loki role/layer flags and pre-deployment configuration fingerprint
Limitations: opt-in public HTTPS/package-install test skipped; no paid inference or live Discord delivery exercised
```

- Added read-only catalog placement/eligibility metadata and an inline inspector
  behind generated layer names. The bot editor lists assembly stages, inserts
  shared templates in selected order, and separates compaction. Runtime renderers,
  default prompt text, context assembly, grants and saved configurations are unchanged.
- Inspectors show saved template text/roles/IDs/revisions, overrides, automatic
  variants, draft personality/tail sources and unresolved placeholders. Status
  labels distinguish permission to inject from configuration/event applicability,
  disabled text and empty sources. Drafts and expanded inspection survive polling;
  a dashboard/server metadata mismatch produces an explicit notice.
- Backend regressions compare inspection placement with assembled ordinary,
  slash and panel requests, including memory, event tails and intervening repair
  text. Focused prompt suite: 17 passed. Browser coverage exercises keyboard
  expansion, unsaved source previews, shared selection order, plugin/role/image
  gates, global plugin disablement on refresh, silence variants, blank overrides,
  zero inspection mutations and cancelled-draft preservation. The existing prompt
  toggle/override/reset test also passes in the full collection.
- Initial new-test runs needed fixture corrections: the dynamic-tail ordering
  fixture had an empty tail (correctly omitted), and the browser test used an
  incorrect refresh-button accessible name. Corrected focused checks and the final
  full gate passed. Two dependency deprecation warnings remain informational.
- The isolated browser screenshot was visually inspected at 1440×1000; the compact
  docked layout retains its row controls and expands readable template/source
  details in place. Evidence remains ignored under
  `web/test-results/prompt-inspector-prompt-in-8446e--gates-and-preserves-drafts/`.
- A read-only live check confirmed Loki has role `council` with director text
  checked: the existing runtime role gate skips that layer. The dynamic tail
  already follows personality and conversation/tool exchanges; alphabetical
  presentation had obscured this order.

## Global Secretary ledger and configurable memory ceilings (2026-09-26)

```text
Commit: eecd50f1d5f9d854e5b8ed5377aff810e7f71c87 plus feat/secretary-global-ledger changes; dirty at start/end: true/true
Backend scope: full collection
Backend result: 1542 passed, 0 failed, 0 errors, 1 skipped; exit 0; command 349.290 seconds
Frontend format/build: passed; exits 0/0; durations 1.809/5.314 seconds
Browser tests: 63 passed; full Playwright collection; command 117.916 seconds
Evidence: test-results/verification/result.json; /tmp/secretary-global-full-check.log
Classification: mocked Discord/provider adapters plus local integration and browser fixtures
Live checks: read-only configuration/reminder inventory and pre-migration application snapshot
Limitations: opt-in public HTTPS/package-install test skipped; live Discord reminder delivery not exercised
```

- Secretary now has one ledger per bot across rooms, DMs and slash contexts,
  independent of global memory. Listing and ID-based changes retain bot isolation.
  Snoozing/editing elsewhere preserves the saved delivery route. Explicit
  `destination` choices and `destinations` discovery let a bot choose a permitted
  observed channel or the fixed owner's DM; current/default slash routing remains.
  Dashboard guidance documents bot-wide visibility, including private reminders.
- Keys are unique per bot. The upgrade preserves every alarm and handles legacy
  collisions with deterministic key suffixes, without deleting, merging or
  rescheduling rows. Tests cover collisions with existing suffixed keys, repeated
  migrations, cross-context retries, parallel calls, revision protection during
  DM resolution, revoked grants/rooms and clean-slate boundaries. Owner API edits
  still enforce authentication, CSRF and revisions, including explicit moves.
- The configurable private/global memory maximum is 128,000 characters. Defaults
  remain 48,000, with unchanged per-note and consolidation rules. Regressions save
  the new maximum through the owner service and dashboard, write through both
  tools to the budget/headroom boundary, reject oversized notes and preserve
  other budgets/grants. No live configuration was edited for this change.
- Initial full backend run: 1541 passed, 1 failed, 1 skipped. The failed subprocess
  cleanup test encountered Linux ESRCH while reading a child that had just exited;
  its fixture previously handled only ENOENT. Both exit races now count as a gone
  child; application timeout/cleanup behavior is unchanged. An isolated rerun
  passed. A subsequent gate stopped at formatting of that exception tuple; after
  formatting, the final full gate passed in 476.019 seconds. Initial evidence is
  retained locally in `/tmp/secretary-global-first-check.log` and
  `/tmp/secretary-global-first-result.json`.
- Agent-browser opened the isolated fixture dashboard, navigated to Secretary,
  and inspected both docked and maximized layouts. The updated notice, settings
  and ledger rendered, with no page errors, error overlay or horizontal overflow.
  Screenshots were visually checked and remain under ignored
  `test-results/secretary-global/`. React review found no new hooks, effects,
  network calls or state introduced by the two TSX text changes.
- Consistent pre-migration snapshot:
  `/home/codexy/.local/share/hortator-snapshots/20260926T064405699468Z-d2a18c361d14`,
  source `eecd50f1d5f9d854e5b8ed5377aff810e7f71c87`, 1,655 files,
  3,720,975,979 bytes. No snapshot restore or synthetic Discord message was used.

## Secretary slash routing and private owner DMs (2026-09-26)

```text
Commit: 98d680b330d9c29d3c00a00b5db96895c966c5d0 plus hotfix/secretary-slash-routing changes; dirty at start/end: true/true
Backend scope: full collection
Backend result: 1523 passed, 0 failed, 0 errors, 1 skipped; exit 0; pytest 331.95 seconds
Frontend format/build: passed; exits 0/0; durations 1.783/5.337 seconds
Browser tests: 62 passed; full Playwright collection; command 115.518 seconds
Evidence: test-results/verification/result.json; /tmp/secretary-full-check.log
Classification: mocked Discord/provider adapters plus local integration and browser fixtures
Live checks: read-only incident diagnosis; application pre-change snapshot
Limitations: opt-in public HTTPS/package-install test skipped; live reminder delivery not exercised
```

- The failed slash turn passed `slash:<bot>:<channel>` to the ordinary reminder
  scope gate. The source was also outside configured rooms, so stripping the
  prefix alone would not supply a valid future destination. No alarm was saved.
- Owner-approved routing now resolves public configured-room slash requests to
  that room, and private/outside-room requests to the immutable owner's DM.
  The connector persists bot/application/channel bindings; no interaction token,
  model-chosen recipient or public delivery fallback is used. Isolated slash
  inference continues to exclude ambient room/DM history.
- Secretary grants owner-only DM intake as well as scheduled delivery. Owner DM
  messages receive directed priority even with the timer disabled; idle cadence
  does not generate DM chatter. Grants, application identity and recipient checks
  apply, and saved alarms retain ordinary scheduler/outbox failure semantics.
- Eighteen new regressions cover real slash ingress with mocked provider calls,
  delayed wakes into rooms/DMs, later private snoozes, restart persistence,
  grant deferral, reset cancellation, refused DM resolution, wrong recipient,
  identity changes, disabled grants, unrelated humans/webhooks/bots/group DMs and
  unauthenticated synthetic slash contexts. The focused four-module selection
  passed 109 tests; the final full gate passed in 457.724 seconds.
- Playwright verifies the **Private DM to owner** label alongside editing,
  snoozing, cancelling and revision protection. Agent-browser also opened the
  isolated fixture dashboard and Secretary settings: meaningful page content,
  updated DM guidance, no error overlay or page errors. Screenshots were visually
  inspected and remain ignored/local. An initial browser connection preceded
  fixture startup and was refused; verification succeeded after it was listening.
- Consistent pre-migration application snapshot:
  `/home/codexy/.local/share/hortator-snapshots/20260926T055357548289Z-ebb68da7cc50`;
  source `98d680b330d9c29d3c00a00b5db96895c966c5d0`, 1,652 files,
  3,703,114,182 bytes. No failed live reminder was recreated and no bot/provider
  configuration was changed. Deployment startup identity remains available through
  authenticated `/api/version` and the external refresh-helper receipt.

## Remaining hosted Screen working-directory failure (2026-09-25)

- **Source:** follow-up on `feat/secretary` at `a90dc3e`, dirty during the
  focused run. The operator explicitly authorized pushing the correction and
  squash-merging PR #67 after successful checks for this task.
- **Hosted evidence:** runs `36167822411` and `36167818587` each reported
  **1 failed, 1,485 passed, 19 skipped**. The first portability patch got the
  disposable Screen session started, but its subsequent control command still
  inherited `run()`'s default `/home/codexy/codex/astra-council_cabinet` working
  directory. That directory exists locally and is absent on hosted runners.
  This was missed by the earlier local validation; it was not a Secretary
  scheduling or reminder-editing failure.
- **Correction:** commands without repository work inherit the caller's working
  directory. Git/build operations still supply the verified root explicitly;
  the deployment's canonical root, launcher and shared terminal are unchanged.
- **Regression evidence:** the new inherited/explicit-directory test failed
  before the fix, reproducing the hidden path dependency locally. After the
  fix, Ruff lint/format passed and `uv run pytest -q tests/test_next_feature.py`
  passed **19 tests in 2.13 seconds**, including real isolated Screen shutdown
  and preservation of unrelated foreground commands.
- **Scope:** focused local integration, no live Discord/provider or reminder
  changes. No check was skipped to repair CI. Remote validation and merge must
  be established from PR #67's checks on the pushed revision; this entry does
  not claim the earlier failed runs passed. Local logs are ignored files under
  `/tmp/secretary-ci-{latest-pr,latest-push,cwd-red}.log`.

## Secretary owner editing and portable CI terminal fixture (2026-09-25)

- **Source:** follow-up on unmerged `feat/secretary` at `1ca6e24`, with the
  changes uncommitted during validation. No workflow gate was removed or relaxed.
- **Hosted failure:** PR #67 runs `36164120038` (pull request) and `36164090595`
  (push) both failed `test_real_screen_stop_preserves_shell_and_ignores_unrelated_commands`:
  **1 failed, 1,485 passed, 19 skipped** each. The disposable Screen fixture used
  `/home/codexy/.screenrc`, absent on GitHub's runner. It now creates a test-only
  configuration and a short, private socket directory; the real shared Screen
  configuration and runtime are untouched by the test. The first local attempt
  used a pytest-nested socket path that exceeded the Unix socket limit; the short
  temporary directory corrected that before the passing runs below. A separate
  isolated reproduction confirmed that a missing Screen config returns exit 0
  but creates no session, matching the hosted failure.
- **Focused backend:** `uv run pytest -q tests/test_secretary.py
  tests/test_next_feature.py`: **48 passed**, two existing TestClient/AnyIO
  deprecation warnings, 9.26 seconds. Owner update/cancel remain authenticated,
  revision-checked and usable with the plugin disabled. Editing preserves the
  due time/state, including cancelled reminders.
- **Full gate:** `./scripts/check.sh`, exit 0 in **470.73 seconds**; source
  `1ca6e24` dirty at start and finish. Full backend collection: **1,504 passed,
  one opt-in public-download skip, zero failures** in 341.43 seconds. Ruff
  lint/format, four verification-runner self-tests, frontend formatting and
  TypeScript/Vite build passed. Full Playwright: **62 passed in 2.0 minutes**.
- **Focused dashboard:** TypeScript/Vite build passed; Secretary Playwright
  suite **2 passed in 5.5 seconds**. Coverage includes message/repeat edits,
  one-off conversion, snooze/cancel, empty-text rejection, unsaved navigation,
  pending-save protection and retaining a draft after HTTP 409. The initial
  test used Escape after disabling its focused button, which leaves focus
  outside the dialog; the final assertion uses the explicit Close control.
- **Browser review:** agent-browser loaded the isolated fixture dashboard,
  inspected the populated reminder editor with a browser-only fixture and found
  both fields, no error overlay and no browser errors. The editor and populated
  owner-ledger screenshots were reviewed. Responses in browser tests
  are mocked; backend API tests exercise real fixture transactions. No live
  Discord/provider request or reminder mutation is part of this verification.
- **Evidence:** ignored/local `/tmp/secretary-owner-{focused,browser,build,check}.log`,
  `test-results/verification/`, and `web/test-results/secretary-*/`.
  Remote checks must rerun after the owner pushes the follow-up; the earlier red
  checks are not presented as green.

## Experimental Secretary alarms and snooze (2026-09-25)

- **Source:** `feat/secretary`, prepared by renaming the clean `feat/next_feature`
  placeholder at `afc91474c0ed878698e726570286d80c15a1e8cc`. The integrated
  `./scripts/check.sh` run began/ended on that revision plus the uncommitted
  implementation (dirty/dirty); it is not a clean-commit validation claim.
- **Full check:** exit 0, 486.00 seconds. Full backend collection: **1,503 passed,
  one skipped, zero failures**, 349.40 seconds. The skip remains the opt-in public
  package download. Two upstream TestClient/AnyIO deprecations remain visible.
  Ruff check/format, four verification-runner tests, locked dependency setup,
  frontend formatting and TypeScript/Vite build all passed. Full Playwright:
  **61 passed in 2.1 minutes** against isolated port-18000 fixture data.
- **Final focused follow-ups:** bounded model-ledger pagination and explicit
  usage examples were added during the broad run; the final Secretary suite
  passed **30 tests in 7.18 seconds**. This is separate focused evidence, not
  30 additional tests in the recorded full collection. The final panel layout
  was rebuilt and its browser test rerun: **1 passed in 4.3 seconds**. Preliminary
  fixture assumptions and TSX prop mismatches were corrected before these passes.
- **Coverage:** idle waiting without workers/typing, fresh timer-off turns,
  cadence/cooldown bypass, ordinary admission gates, human priority, recurring
  downtime coalescing, snooze/update/cancel, ownership, quotas, date validation,
  idempotent creation, usage/paging, atomic stale-claim rejection, failed/silent/
  cancelled occurrences, restart persistence, inactive retention, scoped clean
  slate, API session/CSRF/revision protection and dashboard controls.
- **Browser review:** agent-browser inspected the isolated test dashboard,
  Secretary settings and empty ledger; no browser errors or error overlay.
  Playwright's final populated-ledger screenshot was inspected after simplifying
  the operator introduction and fixing the reminder row layout. Evidence is
  ignored/local: `test-results/verification/result.json`, its JUnit file,
  `web/test-results/secretary-*/secretary-ledger.png`, and
  `/tmp/hortator-secretary-{check,focused,browser,final-build}.log`.
- **Live preparation:** no running turns, researchers or pending completion
  wakes at inspection. The existing runtime captured a consistent pre-upgrade
  snapshot `20260925T164441738809Z-84968ff34564` under the external snapshots
  directory, identifying clean pre-upgrade source `afc9147`, and resumed with
  `paused=false`. No live bot grants, memories or provider settings were edited.
- **Limits:** automated provider/Discord responses are fixtures; no paid model
  call or live reminder message was sent. Secretary ships disabled. Natural-
  language scheduling and live Discord delivery remain operator acceptance.
  Deployment follows the existing commit/build/shared-Screen refresh procedure;
  its external `logs/next-feature.json` receipt records the deployed identities.

## Audit hardening and preservation review (2026-09-23)

- **Source:** `feat/audit_hardening`; slash contract fix `3a010f6` and integrated
  implementation `2cfa832`. The full check started on `3a010f6` plus the uncommitted
  implementation, which was committed unchanged during validation. The runner
  records both revision/dirty states; this is not presented as a clean-start run.
- **Backend scope/result:** full collection, **1,474 passed, one skipped, zero
  failures in 304.01 seconds**. The skipped public-package download is opt-in.
  Two upstream TestClient/AnyIO deprecations remain unsuppressed. Ruff lint/format
  and four verification-runner tests passed. The runner also has an isolated
  failure-propagation test; its synthetic output is not counted as suite evidence.
- **Frontend:** formatting and TypeScript/Vite build passed. The initial integrated
  browser run had 59 passes and one order-dependent legacy assertion failure.
  The assertion now checks the three named fixture cards instead of a global bot
  count. A rerun exposed an intentionally visible server/dashboard stamp mismatch
  after committing source; rebuilding resolved the test setup. The final complete
  browser run passed **60 tests in 1.9 minutes**, exit zero. No application source
  changed after the full backend pass; only this browser assertion and docs did.
  The original failed integrated result is retained, not relabeled as passed.
- **Evidence:** ignored `test-results/verification/result.json` and `pytest.xml`;
  the owner-requested local audit response archives final results inside ignored
  `audit/`. The supplied audit and logs remain unchanged and uncommitted.
- **Classification:** mocked provider/Discord adapters and local integration,
  including real isolated shell tests and a separate seeded browser server;
  no live research request or Discord message was sent for acceptance.
- **Review:** three delegated reviewers covered backend lifecycle/metrics,
  plugin/CI wiring, test support and independent integration review. Shared helpers
  moved mechanically with AST preservation checks; detector policies remain
  deliberately distinct. Pre-entry cancellation requires the retained callback.
- **Documentation:** all 57 relocated feature rules and nine retained cross-cutting
  rules accounted for; original operating prefix and complete dated plan retained.
  Newest-first indexes include nested dated verification sections. The older claim
  that research reused ordinary answer detection was true at commit `6039d92`;
  PR #62 changed that later. Historical evidence is not rewritten as current fact.
- **Outstanding:** publishing the workflow and requiring its status check, dependency
  compatibility migration, broader turn-loop/frontend decomposition, and live
  research acceptance below. Adding local YAML does not enforce remote merging.

Live research acceptance checklist (not run in this maintenance task):

- [ ] Four scoped assignments create four jobs, one ordinary tool call each.
- [ ] Parent acknowledges in a new message and stops typing while workers run.
- [ ] Completion wakes the parent with fresh context and a new message, no edits.
- [ ] Refined dispatch shares the original task budget and rejects duplicates.
- [ ] Failed/empty native search preserves evidence, metrics and honest reporting.

## Slash acknowledgement contract aligned with merged tuning (2026-09-23)

- **Source:** `hotfix/slash_ack_contract`, based on merged `a93538b`, with this
  contract-only patch. The owner explicitly retained PR #44's 30 attempts and
  90 ms retry gaps inside the original 2.9-second window. Running constants and
  behavior are unchanged; the source edit corrects their stale comment.
- **Focused backend:** 53 slash tests passed in 10.83 seconds. The formerly
  failing exhaustion test now pins 30 deferrals and three receipt reads. A
  separate assertion pins the real defaults before the fixture removes retry
  sleeps. Existing stale-interaction, cancellation, receipt and no-work-on-
  failure cases remain covered.
- **Full backend:** `uv run pytest -q --durations=10` completed with **1,456
  passed, one skipped, two dependency deprecation warnings in 304.15 seconds**.
  The audit's known failing test is resolved; no warning suppression was added.
- **Static checks:** Ruff lint and format checks passed across `hortator`,
  `tests` and `scripts`; `git diff --check` passed. **Frontend:** not rerun;
  no UI or frontend dependency change.
- **Live checks:** no Discord/provider probes, configuration writes or runtime
  restart. Current contract documents and standing instructions are aligned;
  earlier verification evidence remains historical. `/audit/` is ignored and
  its three supplied files retain their original hashes. CI and broader audit
  changes remain separate work.

## Shared research-task dispatch budget (2026-09-23)

- Renamed the clean, merged `1c12e9e` placeholder to
  `feat/research_followup_cycles`. The owner selected three total dispatch
  batches: initial research plus at most two batches of refined questions.
  This is a granted capability for any council bot; Loki remains the alpha
  tester, with no bot-specific runtime rule or extra grants for stable members.
- The research plugin now admits parent-bot follow-up submissions using the
  current turn's durably claimed results. All sibling waves and descendants
  share one saved allowance. Each dispatch turn spends once; failed inserts
  roll back the budget, duplicate submissions recover without spending, and
  retaining descendants prevents aged-out initial jobs from resetting it.
  Increasing configuration does not replenish existing tasks; lowering it is
  respected. Legacy jobs without ancestry can report but cannot refine.
- **218 backend tests passed** across researcher transport/validation/fan-out,
  the new cycle suite, background dispatch/batching/receipts/lifecycle, runtime,
  prompt layers, clean-slate controls and snapshots. The new end-to-end case
  dispatches, acknowledges, sleeps, wakes and refines through three batches,
  then rejects a fourth. It checks worker release after each acknowledgement,
  four new Discord sends and zero edits. Scope, forged ancestry, lowered/one
  batch limits, retention, recovery and failed job insertion are covered.
  Two existing dependency deprecation warnings remain.
- **Two Playwright tests passed** using an isolated `/tmp` dashboard build and
  port 18380. The research-only field defaults to three, allows one or larger
  integers with no fixed ceiling, rejects missing/zero values, and saves/reopens
  seven. Existing search controls, custom text, bot settings, fan-out inheritance
  and job inspection remain covered. TypeScript, Vite, scoped formatting, Ruff
  and `git diff --check` pass. Provider/Discord tests use mocks; no paid research
  or test message was generated.
- Before deployment, live turns, requests, active jobs and pending notifications
  were all zero. The lifecycle-owned snapshot API captured
  `20260923T140522056933Z-873509e35197` (**Before research follow-up batches**),
  1,558 files, under `/home/codexy/.local/share/hortator-snapshots`, then resumed
  the prior runtime mode. Snapshot verification passed for the complete file
  inventory/hashes, SQLite checks and matching-key decryption;
  its private receipt is `logs/research-cycles-before-snapshot.json`. This is a
  pre-change recovery snapshot: restore with its compatible code/schema. It
  does not replace the independent manual host archive pointer.
- Release procedure: commit source, recheck idle work, refresh the shared Screen
  runtime, then narrowly update the two saved background instruction templates
  and set the approved global batch allowance to three. Preserve grants,
  providers, main-bot round/call limits and other custom prompt text. The refresh
  receipt at `logs/next-feature.json` records dashboard/server startup identity;
  the private `logs/research-cycles-release.json` records live configuration and
  readback checks. Real research quality/refinement decisions remain an owner
  acceptance check during normal conversations.

## Researcher search breadth controls (2026-09-23)

- Renamed the prepared `feat/next_feature` placeholder at merged `398a37d`
  to `feat/research_search_controls`, preserving the owner's new CPA_proxy
  operating note. No source checkout, merge, history rewrite or push was needed.
- Verified Xiaomi's current Web search tool schema: `max_keyword` and `limit`
  both accept 1–50; the API documents defaults of five. The plugin now exposes
  separate controls with the owner's chosen defaults of three queries and five
  results per query, saving effective limits in each job. Saved query counts,
  custom prompts, unrelated fields and per-bot overrides remain intact.
- Narrow guidance changes distinguish insufficient results/model-written tool
  claims from structured native errors. No local search loop, background service
  change, automatic paid retry, language policy or shell grant was added.
- **112 backend tests passed**, covering native streamed/buffered requests,
  defaults and older configurations, upper-bound values, per-bot overrides,
  configuration rejection, source/error/private-reasoning preservation, report
  validation, fan-out and dispatch handoff. **Two Playwright tests passed** on
  isolated port 18376 with a `/tmp` dashboard build: both search fields display
  correct defaults/bounds, reject blank/zero/51, save/reopen 50, and preserve
  custom prompts and unrelated bot configuration. Existing job controls and
  bot fan-out inheritance remain functional.
- TypeScript, Vite, scoped Prettier, Ruff and `git diff --check` pass. All provider
  and browser acceptance tests use synthetic responses and isolated test data;
  no paid research or Discord test message was generated.
- Deployment uses the committed-source shared-Screen refresh after checking for
  idle turns/jobs; its `logs/next-feature.json` receipt records matching startup
  and dashboard identities. The approved live configuration edit sets 3 × 5
  and removes only the repeated-search requirement from the researcher prompt,
  adding the agreed evidence/error guidance while preserving other custom text.
  Real source quality and Xiaomi's native search availability remain live
  acceptance checks for the owner's next research assignment.
- Follow-up UI clarification changes only the researcher editor: **Maximum
  search queries** replaces the ambiguous round-based label, and an explicit
  notice states one research pass per job. No backend behavior or live settings
  changed. The two existing browser tests passed again on isolated port 18378;
  TypeScript, Vite, scoped formatting and diff checks also passed. Ordinary bot
  round/call controls and the legacy interface were not edited.

## Background research lifecycle hardening (2026-09-23)

- Branched the clean merged `6039d92` placeholder to
  `feat/background_research_lifecycle`. The owner requested real dispatch/return
  behavior and new progress messages, never edits of old answers. GPT-6 Sol
  independently implemented receipt/report defenses and lifecycle tests;
  GPT-6 Luna at maximum reasoning reviewed the implementation adversarially.
- Notified dispatch now finishes its accepted batch, stops renewing typing,
  and requests one text-only acknowledgement. All new workers in a mixed batch
  wait behind that acknowledgement; an entirely notification-disabled batch
  releases workers after its tool batch for explicit polling. Parent completion
  releases independent workers without renewing deadlines. Accepted work and
  notifications survive a failed acknowledgement; no text tool call is executed.
- Completion waves atomically claim same-origin/bot/channel/plugin siblings
  alongside creating their turn, retain bounded durable receipts and cumulative
  progress, and send through the ordinary new-message outbox. Overflow stays
  pending. Receipt data is not copied three times into prompt layers. Retention
  protects siblings while a worker, notification or reporting turn needs them.
- Fixed a double-cancellation bug exposed by reset tests: cancellation could
  interrupt typing cleanup and leave a turn marked running. Turn tasks are now
  joined after their first cancellation; all pre-entry cancellations receive
  terminal bookkeeping, including release of dispatch gates.
- Literal XML/JSON tool envelopes following a prose preface fail research
  validation while preserving output, metrics and private diagnostic evidence.
  Quoted/fenced examples and ordinary JSON findings remain accepted. Partial
  reports retain their explicit incomplete status; job receipts expose it.
- **Final focused suite: 131 passed**, covering five/sixteen-job handoff, mixed
  notification settings, partial two-of-five and final waves, failed siblings,
  malformed acknowledgements, notice overflow, scoped atomic claim rollback,
  retention, deadline expiry before paid work, single prompt injection, receipt
  trimming, report validation, reset/grant cancellation, human supersession,
  provider concurrency, restart without replay and prompt switches.
- The broader suite run returned **1,378 passed, one skipped, one failure**.
  The failure is pre-existing: `test_five_attempts_and_three_missing_receipts_stop_without_work`
  expects five slash acknowledgement attempts, while both this checkout and
  baseline `6039d92` define `ACK_ATTEMPTS = 30` and a 90 ms gap. No slash settings
  were changed for this background-job task. Ruff and `git diff --check` pass.
- All provider/Discord acceptance scenarios above use mocks and isolated test
  databases. No paid probe, live memory rewrite, grant/profile adjustment or
  forced interruption of Loki's in-flight turn was used for validation. Live
  conversational acceptance remains an owner test after deployment.
- Luna's final review found no remaining lifecycle blocker. Its last wording
  correction names prior notifications `previously_claimed`, not "notified":
  a claimed follow-up can fail before delivery. The final terminology adjustment
  passed the 28 handoff/batch/prompt regression tests. Restart is guarded by zero
  active turns/outstanding jobs, using the shared Screen refresh workflow and
  matching dashboard/server build identities.

## Configurable researcher fan-out (2026-09-23)

- Continued the active unmerged `hotfix/research_observability` branch. Kept
  invalid-report validation in its preceding independent commit and implemented
  the owner's subsequent fan-out request with parallel backend/dashboard work.
  No live memory, prompt, provider or bot configuration was rewritten.
- Research `max_parallel_jobs` defaults to four and validates integers of at
  least four, without a fixed upper ceiling. Global plugin configuration and
  optional per-bot Capabilities override use the ordinary merge contract. Blank
  bot override inherits; blank global input stays visibly invalid instead of
  displaying a fallback that differs from the draft. Other fields/drafts remain
  intact. The legacy dashboard is untouched.
- Replaced the hidden one-job/two-worker/global-eight/per-turn-two restrictions
  with the current per-bot/plugin outstanding allowance. Active work and pending
  notifications consume slots across channels. One start creates one job and
  consumes one tool call; normal round/call limits, provider slots, deadlines,
  grants and completion/cancellation rules remain authoritative. Current capacity
  appears in tool guidance, results and queued events. Large outstanding groups
  stay inspectable; settled history remains bounded and chronologically ordered.
- **127 backend tests passed**, including 28 new fan-out cases: four/sixteen
  simultaneous workers, global and bot API validation, sixty outstanding jobs,
  reading a result to free capacity, deduplication at capacity, cancellation/join
  of all workers, restart without replay, one notification claim per job, narrower
  provider concurrency, deadlines covering provider-queue waits, and actual
  engine round/call accounting. This also reran malformed-report validation,
  ordinary runtime, provider retries, plugins, agentic API/runtime and owned
  concurrency checks. Two existing dependency deprecation warnings remain.
- **Two Playwright browser tests passed** using isolated fixture data and a build
  under `/tmp` on port 18374. Covered global limit 16, bot override 24, min/blank
  rejection, no maximum attribute, draft retention across tabs, inheritance and
  unchanged unrelated configuration, plus saved-job inspection/cancellation.
  TypeScript, Vite, scoped Prettier, Ruff and diff checks passed. All inference
  and browser job evidence used mocks/fixtures; no paid fan-out or Discord test
  messages were sent.
- Read-only deployment preparation confirmed Loki's existing eight calls per
  round/eight rounds and research provider concurrency of eight. These values
  were preserved. Final deployment uses the committed-source shared-Screen
  refresh; `logs/next-feature.json` records the verified matching server/dashboard
  build. Owner acceptance remains a live four-assignment fan-out, inspecting
  individual results and completion follow-ups before increasing the allowance.

## Research output validation versus owner cancellation (2026-09-23)

- Continued the clean, unmerged `hotfix/research_observability` branch after the
  owner asked whether stopping Luna caused its malformed report. Exact stored
  sequence: request `req_c150179749314278af6d` finished normally at **09:35:12.621**
  and its job was saved completed at **09:35:12.623**. The owner disabled research
  at **09:35:34.343**; that cancelled a different, main-generation request
  `req_b7a5609d27fd4584848e` and revoked the pending follow-up. All times are
  Europe/Madrid (+02:00). The malformed result preceded cancellation by 21.7 s.
- Research now reuses the ordinary answer-envelope detector to reject literal
  tool-call-shaped content. Unhandled native calls and empty reports also fail
  validation. The job records `failed`, `complete: false`, explicit validation
  cause and request identity, retaining output, source annotations and metrics
  through existing scoped reads. Provider request evidence still truthfully says
  it completed; this does not affect circuit health or trigger paid repair calls.
  Existing historical jobs/requests and operator prompts/configuration are intact.
- The generic job result-error path reuses normal grants, redaction and byte
  limits before saving failed evidence. Failure notifications retain existing
  at-most-once behavior and can be read/dismissed normally. Interrupted streams
  remain cancelled, not malformed completed reports; valid prose and fenced
  tool examples remain accepted. Partial output-limit reports keep their existing
  saved-but-incomplete semantics. No schema or dashboard-source change was needed.
- **69 targeted backend tests passed**, including 13 new cases across streamed
  and buffered malformed/native/empty output, valid examples, actual partial-SSE
  cancellation, retained private diagnostics, failure feedback and result reads,
  deduplicated submissions, unchanged provider health, credential redaction,
  byte bounds and cross-channel refusal. Existing research/background ownership,
  runtime, feedback and concurrency checks passed. Two existing dependency
  deprecation warnings remain. Fixtures used controlled HTTP responses, not paid
  live research or Discord messages. Ruff and diff checks passed.
- Deployment follows the committed-source shared-Screen refresh after active
  turns/jobs finish; the external `logs/next-feature.json` receipt identifies the
  resulting server/dashboard build. No historical research was rerun for testing.

## Loki memory/research live audit and dashboard wording (2026-09-23)

- Renamed clean prepared `feat/next_feature` at `063358f` (main/origin/main)
  to `hotfix/research_observability`. Read-only audit window:
  **07:40–09:40 Europe/Madrid (+02:00)**. No paid diagnostic requests, Discord
  messages, memory edits or runtime-configuration writes were made for the audit.
- Memory maintenance turn `turn_67ad039a7c244cc19e0f`, events **54515–54578**,
  ran from 09:10 to 09:14. Compared its first request's injected global notebook
  with current saved notes: **28 → 23 notes; 46,125 → 35,361 characters**,
  reclaiming **10,764 (23.3%)** and leaving **12,639** below the 48,000 target.
  Nineteen successful mutations: eleven writes/replacements and eight deletes;
  three new consolidated notes replaced overlapping historical entries. The
  initial write reached 48,003, triggered the intended overshoot warning, and
  the next deletion brought usage under the target. No rejected memory writes.
- Qualitative review: merged project/history and behavioral notes; preserved and
  expanded the prior search-fix explanation, including that `read_result` is an
  operation, not a standalone tool. No notebook reset occurred. It is not an
  accuracy certificate: a retained technical note says a tool round decrements
  per call and top-level `max_tokens` covers visible output only. Those rules are
  misleading in this harness; multiple calls share a round and output accounting
  depends on the native provider. The note's 16K researcher ceiling also predates
  the owner's later 65,535 configuration. Leave correction to the bot/operator.
- Two live research jobs reached stored `completed`, both via profile model
  `xiaomi/mimo-v2.6-flash` on provider **CPA_proxy**, not a direct MiMo transport.
  Both were single-attempt requests with native search evidence and no reported
  search errors. This verifies transport/usage capture, not report quality.

  | Assignment | Request time | TTFT | TPS | Completion / reasoning tokens | Supplied sources | Outcome |
  | --- | ---: | ---: | ---: | ---: | ---: | --- |
  | Coyote dossier | 47.5 s | 16.45 s | 42.5 | 1,321 / 195 | 1 | Usable but thin report; unsupported material explicitly flagged |
  | Luna comparison | 10.6 s | 8.28 s | 54.0 | 124 / 70 | 3 | Literal tool-call markup instead of a research report |

  Completion includes reasoning; TPS excludes time before the first streamed
  token. Recorded inference costs were $0.00110044 and $0.00041052 respectively;
  search costs are unknown and excluded. Upstream usage reported one search/page
  for the first and three for the second. No independent source-fact audit was
  performed; these are saved request/result observations.
- Coyote job `bg_619cd881192745b399b6` completed after its submitting turn ended,
  then triggered exactly one follow-up (`turn_442162ed8cf34ff7a356`), which read
  the result and delivered an answer. One initial invalid-JSON research call at
  **54441** was repaired within that original turn before the successful start.
- At **54677–54686**, Loki attempted five model-comparison assignments. Luna job
  `bg_e1aa005ba2044664863b` was admitted; four subsequent starts were rejected by
  the **one outstanding job per bot** rule before any worker/provider request.
  Global capacity is two workers/eight queued-or-running jobs; unread completion
  notifications also occupy a bot's admission slot. Rejected assignments are
  not queued for later. No fan-out is implemented by this audit.
- Luna result `req_c150179749314278af6d` contains two `<tool_call>` blocks as
  ordinary content, empty native `tool_calls`, and `finish_reason=stop`. The
  current predicate therefore sets `complete=true` despite there being no report.
  This is an identified validation gap for follow-up; the evidence does not locate
  the malformed output at the model versus proxy. Preserve raw evidence and do
  not execute content as tools. The pending notification was revoked when the
  owner disabled the plugin at **54696**, not lost in a worker crash.
- Other window events: 14 sent turns, four cancelled and no failed turns;
  one cancellation superseded an unsent draft with newer directed input, three
  followed dashboard researcher configuration/enablement changes. No provider
  failure/retry event occurred. Two Discord reconnects resumed in 556/279 ms.
  No ordinary web-search retest in this window establishes resolution of Loki's
  earlier recovery behavior.
- Official [MiMo Web Search documentation](https://mimo.mi.com/docs/en-US/quick-start/usage-guide/text-generation/tool-calling/web-search)
  checked again: `max_keyword` limits query expansions **within** a search round,
  not round count or words in a query. Renamed the modern field to **Search queries
  per search round (maximum)** with explanatory help, and clarified the existing
  outstanding-job restriction. Wire values, limits and saved prompts are unchanged.
  The request adapter still sends `limit: 1`; no new interpretation or control of
  that separate native parameter is introduced here.
- TypeScript check, Vite build, targeted Prettier and diff checks passed.
  The existing researcher configuration/job-inspection Playwright test passed
  on isolated port 18364 using `/tmp/hortator-research-observability-web` and
  fixture data. No backend implementation changed. Deployment uses the clean
  committed branch and shared-Screen refresh after active work finishes; the
  external `logs/next-feature.json` receipt records final runtime/build identity.

## Search results lost to tool-context minimization (2026-09-22)

- Renamed clean prepared `feat/next_feature`, at merged main/origin/main
  `2c3f661`, to `hotfix/web_tool_context`. The owner authorized investigation,
  a surgical fix/restart if warranted, and a next-day follow-up note.
- Read-only live evidence confirmed both Brave and DuckDuckGo returned HTTP 200
  with parsed results. In Loki's 21:15 and 21:17 Europe/Madrid tests, completion
  events **53936/53939** and **53966/53969** recorded successful searches, but
  requests `req_eaa580f5c21b43d792f8` and `req_3927277e39764491a545` received only
  omission references. Later rereads did expose snippets: the bot's absolute
  claim that it could never read results overstates the failure.
- Two existing defects explained the complaint: a parallel batch crossing its
  working-set budget minimized every large result even after enough space had
  been freed, and omitted `read_result` pages pointed back to their own new
  receipt rather than the original source/offset. Repeated reads could nest JSON
  wrappers. Duplicated raw HTTP previews/headers crowded out useful search data.
  The new research plugin was disabled and Loki had no research grant; neither
  search nor working-set source changed in that feature.
- Fixed prompt projection without changing stored HTTP evidence: successful
  searches page duplicated HTTP fields explicitly before dropping extracted
  entries; batch minimization stops once the remaining results fit; omitted-page
  recovery retains its source ID and Unicode offset. Native assistant
  continuation fields, tool/result pairing, reread scope/grants and budgets stay
  intact. Loki's 6,000-token setting, configuration and memories were not edited.
- Offline replay of the latest tool batches in those two actual requests, using
  their captured native assistant continuation fields and original tool results,
  changed **zero readable searches to both searches**: 11 and 13 parsed entries
  respectively remained within 6,000 estimated tokens. The earlier four-query
  batch in `req_fbf7605323034ed09cfe` retained two searches/18 entries instead of
  omitting all four. This replay did not send provider or Discord requests, and
  does not establish a new live model answer's behavior.
- **175 backend tests passed**, including five new regressions for immutable
  HTTP evidence/paging, original-source rereads, inspector operation syntax,
  partial-batch retention and failed-engine previews. Existing agentic runtime,
  web search/fetch, HTTP evidence, inspector, feedback, console, concurrency,
  research and background-job tests also passed. Two existing TestClient
  dependency deprecation warnings remain. Ruff and diff checks pass.
- Deployment uses the committed-source shared-Screen `--refresh`; its external
  `logs/next-feature.json` receipt records the actual server/dashboard identity.
  **Tomorrow:** try two brief searches with Loki and inspect whether it uses the
  snippets directly. Explicit paging remains expected under pressure; any stale
  complaint saved in its notes is left for the bot/operator. Research-assistant
  enablement and live acceptance remain separate pending work.

## Background research service and optional MiMo adapter (2026-09-22)

- Renamed the clean prepared `feat/next_feature` at `0f5faf1` (equal to
  main/origin/main) to `feat/sub_agent_researcher`. Linear stages are generic
  jobs/continuations (`30118ee`), optional research adapter (`fe02a92`), then
  dashboard/owner API and boundary refinements. No push or merge is performed.
- **506 backend checks passed** across jobs, research, provider transport/SSE/
  retries, concurrency, addressing, timer-zero/single-shot turns, clean slate,
  prompts, snapshots, ordinary/agentic turns, tools, security, footer/metrics,
  reasoning viewer and slash handling. Fifteen focused job/research tests passed
  again after the final shutdown/diagnostic refinements. Two existing TestClient
  dependency deprecation warnings remain.
- **One pre-existing slash test fails:** `test_five_attempts_and_three_missing_receipts_stop_without_work`
  expects five deferrals; both merged baseline `0f5faf1` and this branch contain
  `ACK_ATTEMPTS=30`, `ACK_RETRY_DELAY=0.090`. Neither slash source nor that test was
  changed by this feature. The mismatch with the older five-attempt contract is
  recorded, not silently resolved during background-job work.
- Coverage uses isolated SQLite fixtures and mocked HTTP/Discord transports:
  detached work, timer-zero completion exactly once, human priority, failed
  follow-up consumption, cancellation before/after worker entry, clean-slate
  revocation, interrupted recovery, scoped pagination, retention, auth/CSRF,
  native streaming/buffered annotations/errors/usage, output caps/incomplete
  reports, identical retry bodies, selected-provider credential isolation and
  cancellation on secondary profile edits. No live MiMo or Discord call validates
  the new capability yet; live bot/profile/plugin settings were not edited.
- **23 modern browser checks passed** across workbench, prompts, snapshots and
  the new researcher settings/job inspector on isolated port 18362 with build
  `/tmp/hortator-research-web`. The new test saves the profile, prompt and caps
  through the fixture API without enabling the plugin/changing Ada; synthetic
  job responses verify paging display and owner cancellation. Two initial test
  selectors were corrected to use the existing section button/collapsible result
  panel. Legacy sources remain untouched. TypeScript/Vite build, Ruff formatting/
  lint, targeted Prettier and diff checks pass.
- Deployment procedure: stop/join the existing foreground runtime in shared
  Screen, save a complete external pre-schema backup at
  `/home/codexy/.local/share/hortator-backups/20260922-before-background-research`,
  then rebuild/restart the committed branch using `hortator-next-feature --refresh`.
  Its external `logs/next-feature.json` receipt records actual startup/dashboard
  identity. The experimental plugin starts disabled; owner enablement and live
  search validation remain pending. The generic job service survives its removal.

## Alphabetical configuration lists and selectors (2026-09-21)

- Created `hotfix/dashboard_alphabetical_order` from clean, fast-forwarded main
  `9809553`. Added a shared, nonmutating frontend comparator for displayed names:
  case-insensitive English collation, natural numbers and stable-ID tie breaks.
  All six configuration inventories, their entity selectors and overview lists,
  Quick Open, prompt-layer/template choices, command names and channel/restore
  selectors use it. Configuration tables show Name ascending initially and retain
  manual column sorting. Special options and chronological records stay in their
  intended positions. No Python, runtime configuration or legacy source change.
- **24 existing Playwright checks passed** on isolated port 18361 using the build
  at `/tmp/hortator-alphabetical-web`: workbench, loading/draft behavior, prompt
  controls and snapshots. Updated the existing sort/keyboard assertions to match
  the new defaults. TypeScript/Vite build, targeted Prettier and diff checks pass.
- A separate browser inspection intercepted only the fixture's status response
  with scrambled IDs/names. Bots, providers, profiles, prompts, plugins and rooms
  all displayed `Alpha`, `LOKI - 1`, `loki - 2`, `LOKI - 10`, `Zeta`, in that order.
  The bot's model-profile picker matched, and selecting an ID then reversing API
  order on refresh retained the draft selection. No save was sent. The diagnostic
  screenshot is external at `/tmp/hortator-alphabetical-picker.png`.
- Deployment uses the source commit followed by the shared-Screen `--refresh`
  build/restart and its external matching-version receipt. No live bot/provider
  settings, notes or conversations were changed for testing; no branch is pushed.

## Role mentions activate matching receiving bots (2026-09-20)

- Read-only diagnosis of live message `1551088751583830058` / event `46357`:
  Loki received the human `@syndicate` message in its granted `chaos` room, but
  addressing had no targets. Its interval was zero. Intake only captured user
  mentions/replies; no provider failure caused the missed activation. Discord.py
  already supplies structured role mentions and caches the client's own guild
  member. No privileged member intent or additional network lookup is needed.
- Created `hotfix/role_mention_wakeup` from clean, fast-forwarded main `79ce858`.
  Each receiving client matches its own verified self-member roles and merges
  that first live observation into the shared message. The existing human-ping
  scheduler supplies priority, reply targeting and once-only claims. No dashboard
  switch, global guild/member routing, schema migration or configuration change.
- **161 tests passed** across role mentions, addressing, disabled timers, Discord
  intake/dispatch, clean-slate boundaries, runtime, concurrency and security (two
  existing dependency deprecation warnings). New fixtures exercise both client
  receipt orders, two matching bots, concurrent attachment capture, direct/reply
  overlap, membership changes, duplicates/history, missing/wrong self identity,
  bot/webhook/text/everyone exclusion, room/Hortator scope and scheduling barriers.
  Ruff check/format and diff checks passed. These are controlled transports and
  isolated state, not live Discord/provider acceptance.
- Pre-deployment read-only checks found no running turns/requests. No live role,
  bot/provider setting, memory, prompt or historical message was edited for testing.
  Deployment uses the committed-source shared-Screen `--refresh` workflow; its
  external `logs/next-feature.json` receipt records matching server/dashboard
  identity. The owner's next fresh role ping is the live acceptance check. No
  branch is pushed by this task.

## Global and channel memory mutation counters (2026-09-19)

- Created `hotfix/memory_change_metrics` from clean, fast-forwarded main `bb0904c` after the prior PR was merged. Global memory events now append `units_affected` and `unit_total`; private channel mutations now emit the equivalent `memory.changed` event. Successful budget warnings carry the same counters. Console fields preserve their existing order and append these metrics before messages, for all severities. Writes/replacements count the full saved note, deletions the removed note, and totals use the affected notebook's post-change stored Unicode character count. Expanded evidence identifies the unit as characters.
- **78 tests passed** across memory metrics, channel budgets, global memory and integration, and console behavior (two existing dependency deprecation warnings). Six new parameterized cases cover model/operator mutations in both scopes, Unicode/NUL character accounting, shrinking and equal-length replacement, deletion of existing/missing keys, successful headroom warnings, rejected writes, silent reads/usage discovery, credential-redacted storage and exact append-only field order across INFO/WARNING/ERROR. Ruff check/format and diff checks passed.
- No live notes, quotas, prompts, bot/provider settings, schema or tool-return contracts were changed. No live memory operation, provider call or Discord message was injected for testing. Pre-deployment read-only checks found no active turns/requests. Deployment uses committed-source shared-Screen `--refresh`; its external `logs/next-feature.json` receipt records matching dashboard/server identity. No push is performed.

## Shared image-guidance wording (2026-09-19)

- Branched clean, fast-forwarded main `28d5e66` to `feat/image_guidance_wording` before editing. Replaced only the default `runtime-image-guidance` text with the owner's approved four paragraphs. The same shared prompt now distinguishes current image access from earlier attributed observations and discourages routine disclaimers or permanent memory rules derived from temporary absence. Image transport, selection, expiry, budgets and other prompt templates are unchanged.
- Saved the matching live shared prompt through the authenticated, revision-checked control API, then read it back and verified exact content and unchanged remaining fields (revision 2). No active turns were present at the save check. Previous prompt-only recovery copy: external `logs/image-guidance-before-20260919.json`, mode 0600; this is not a full application snapshot. All bots retain their existing layer switches/overrides, including the two experimental bots whose image-guidance layer was already disabled. No bot memories, summaries, credentials or per-bot settings were changed.
- **62 existing tests passed** across editable prompt layers, vision and per-bot image controls. Ruff check/format and diff checks passed. No new model call, Discord message or synthetic conversation was launched; wording quality and self-maintained memory behavior remain for the owner's natural-use observation. Source deployment uses the committed-source shared-Screen refresh and its external matching-version receipt, with no push.

## One-shot dashboard bot trigger (2026-09-18)

- Created `feat/bot_single_shot` from clean, fast-forwarded main `f118f18` after verifying the preceding work was merged. Added **Trigger** beside Start/Pause in the modern bot table and owner-authenticated `trigger` control. One turn uses existing context/configuration, bypasses the wake/idle gate and personal send cooldown, and preserves configured silence, provider retries, room spacing, grants, budgets and concurrency. Paused bots temporarily connect through the existing owned supervisor and remain paused afterward; timer-off bots stay timer-off. Repeated busy clicks are refused, not queued.
- **221 focused backend tests passed** across one-shot admission/lifecycle, ordinary runtime, timer-off behavior, addressing, typing, slash commands, panels, reasoning viewer, concurrency, gateway notifications and dispatch. Two existing dependency deprecation warnings remain. The final task-registration adjustment was followed by **23 one-shot tests passing** again. Coverage includes paused/running bots, silence, unchanged saved revisions, cancellation before/after task entry, admission guards, request retries inside one turn, temporary gateway teardown, history readiness and a 30-second readiness deadline with no inference on failure. These are isolated fixtures and controlled transports, not live Discord/provider acceptance.
- **Two modern browser tests passed** on isolated port 18341: Trigger admission/cancellation and existing navigation. Browser checks verify active/paused state, timer-off labeling, busy-button disablement and every action fitting inside its table cell. Visually inspected the resulting screenshot after reserving space for the extra button. TypeScript/Vite build, Ruff check/format and diff checks passed. Legacy source and saved bot/provider configuration were not changed.
- Read-only pre-deployment checks found no active turns or provider requests. No live Trigger, Discord send, paid inference, context reset or schema change was performed for testing. Deployment uses the committed-source shared-Screen `--refresh` workflow; its external `logs/next-feature.json` receipt records the final matching dashboard/server identity. No push is part of this task.

## Reasoning viewer duplicate controls and loading recovery (2026-09-18)

- Investigated live event **#39509** on the existing `feat/reasoning_viewer` branch. The affected Loki answer and provider request were completed/sent, with 426 characters of native reasoning still saved; only the private viewer failed. Serializing a single-request/single-page viewer reproduced four identical `custom_id` values, including disabled buttons. Discord requires distinct IDs across components in one message ([component reference](https://docs.discord.com/developers/components/reference#custom-id)). The earlier test transport did not enforce that constraint.
- Navigation now includes each control's direction in its ID while accepting previously saved page handles. Post-acknowledgement failures attempt one plain private status edit with rejected controls/attachments cleared, preserving saved diagnostics and avoiding new inference. If that notice also fails, a separate warning identifies the bot/interaction and explains how to dismiss/reopen the viewer. Raw Discord errors remain in evidence alongside the failed phase and plain explanation. Owner authorization, footer behavior and grants are unchanged.
- **148 focused tests passed** across reasoning viewer, panels, slash commands, runtime and footers. New coverage validates actual serialized ID uniqueness at every first/middle/last boundary, follows emitted controls through the private dispatcher, reproduces Discord 50035 and connection failures after acknowledgement, and verifies notice-failure logging without a public fallback or replay. Ruff format/check and diff checks passed. No live Discord message/click or paid inference was injected; the owner can dismiss old loading placeholders and click their original REASONING buttons after deployment.
- No active turns/requests at the deployment check. Commit/build/restart uses shared-Screen `--refresh` with its external matching-version receipt; no schema, credential, configuration or live diagnostic edits are required.

## Opt-in private Discord reasoning viewer (2026-09-18)

- Created `feat/reasoning_viewer` from clean, fast-forwarded main `f455963`, after the previous PR was merged. Implemented the eight approved points as the independent keyless `reasoning_viewer` capability, disabled globally and per bot by default. Source buttons bind confirmed answers to saved generation requests; exact-owner clicks read private pages or a complete selected-request text download. No inference, tool execution, transcript injection or footer changes are involved.
- **200 focused backend tests passed** across reasoning viewer, panels, slash commands, ordinary runtime, private diagnostics, footers, snapshots, plugins and concurrency. Cases include disabled defaults, final/earlier request selection, partial/missing/opaque captures, exact owner/application/channel/message/request checks, restart persistence, duplicate opens, revocation during acknowledgement/preparation, cancellation, current credential masking, Unicode pagination, download limits, uncertain acknowledgement recovery and coexistence with streamed/buffered answers, panels and attachments. Two existing dependency deprecation warnings remain. These are isolated fixtures and controlled transports, not live Discord/provider acceptance.
- **Two modern workbench browser tests passed** on isolated port 18341: independent reasoning-viewer opt-in/save/reopen/revocation and existing interactive panels. TypeScript/Vite production build, Ruff and diff checks passed. The legacy frontend and footer implementation were not modified.
- Before schema work, stopped the verified shared-Screen runtime and created offline full backup `/home/codexy/.local/share/hortator-backups/20260918-before-reasoning-viewer`. Read-only timestamps confirm the backup finished before the subsequent runtime start. No live bot grants, memories, provider settings or credentials were changed for testing.
- Deployment follows the committed-source shared-Screen `--refresh` workflow; the external `logs/next-feature.json` receipt records the final dashboard/server identity. No live Discord message or paid inference is injected for acceptance. Enable the plugin globally and for a chosen bot, then test a new answer's private REASONING control with the owner account. No push is part of this task.

## Provider completion metrics in the console (2026-09-18)

- Continued the clean active `hotfix/compactation` branch. Each completed provider request now records numeric diagnostic counts/TPS and appends `reasoning_tokens`, `total_tokens`, `tps` to its console line after established fields. Completion lines retain their full suffix instead of the old 320-character preview. No footer code/template/selection, bot/profile configuration, raw billing counts, delivery or provider request parameters changed.
- **243 focused backend tests passed**, including 19 new cases covering generation/compaction, streamed/buffered responses, reported zero versus missing reasoning, fixed-tokenizer estimates, separate tool-call/final-answer counts, private-text exclusion and exact append-only console ordering across severities. Existing console/HTTP evidence, provider retries/streaming/diagnostics, footer and compaction tests passed. Two existing dependency deprecation warnings remain. Ruff checks and formatting passed. These tests use isolated state and controlled HTTP transports, not paid live inference.
- Read-only live evidence from events **#38859 / #38865**: the first request reported 8,805 output tokens, including 8,745 reasoning tokens (47,985.4 ms total, 3,054.7 ms TTFT, calculated 196.0 TPS); the second reported 1,977 output tokens, including 1,915 reasoning tokens (15,167.2 ms total, 4,162.4 ms TTFT, calculated 179.7 TPS). Neither count is a turn aggregate. No running turns/requests were present at the pre-deployment check.
- Deployment uses the committed-source shared-Screen refresh, rebuilding the dashboard stamp without changing its source. The external `$HORTATOR_DATA_DIR/logs/next-feature.json` receipt identifies the resulting server/dashboard commit; no live provider or Discord task is injected just to test metrics.

## Automatic shell job archival and 600-second command ceilings (2026-09-17)

- Branched the clean current checkout to `hotfix/automatic_shell_job_archival`. The observed failure was Hortator's lifetime total of 200 saved shell records, all terminal; expiry removed only logs. Replaced that lifetime admission gate with oldest-eligible automatic metadata archival. Archived IDs remain readable with unchanged ownership; active jobs/running turns, workspace files and original trajectory evidence are preserved. Retained log age/byte quotas remain separate. No provider, bot, memory or credential configuration was changed.
- Raised the allowed global/per-bot command ceiling to 600 seconds without changing the 90-second default/saved settings. The model schema advertises its effective configured limit; registry shell.run allowance now follows it (up to 630 seconds), and worker export allowance remains 10 seconds. Other tool deadlines and parent task/cancellation rules are unchanged.
- **170 backend tests passed, one optional package-network test skipped**, across real shell execution, archival, agentic API/runtime/delivery, workspaces, console, tool feedback, plugins and snapshots. Coverage includes repeated admission beyond a tiny count budget, original output/status reads, cross-bot/channel/turn refusal, protected running turns, byte quotas, expired archive output, process restart, failed/partially completed archive moves, links/duplicate metadata rejection and full backup restoration. Actual short sandbox commands exercised the 600-second configuration and a captured 610-second host timeout; a controlled registry test verifies the 630-second envelope. This is not a claim that a ten-minute command was run to completion. Two existing dependency deprecation warnings remain.
- **Two modern workbench browser tests passed** on isolated port 18341: save/reopen 600 seconds, reject 601 via the API/native field, show automatic archive guidance, and preserve existing file/job evidence inspection. Production TypeScript/Vite build, Ruff check/format, Prettier and diff checks passed. No legacy source changed.
- Created consistent runtime-maintenance snapshot `20260917T062949444910Z-c3715719877b` before deployment: 989 files / 1,454,588,491 bytes. Receipt: external `$HORTATOR_DATA_DIR/logs/shell-archival-backup.json`. Read-only checks found no active turns/requests and the owner had changed the count to 300; preserve that value, seven-day retention and 90-second command setting. No synthetic shell jobs or provider calls were injected into live bot state for acceptance.
- Deployment follows the committed-source shared-Screen refresh; its external `logs/next-feature.json` receipt records final dashboard/server identity. Automatic archival occurs on the next admission needing a recent-record slot; archived metadata remains part of normal `jobs/` backups.

Entries below are dated observations, starting on 2026-09-07; their branch, runtime and deployment statements describe that check, not current state. Inspect actual Git, Screen, startup version and backup metadata when resuming work. Automated provider/Discord tests use controlled transports and synthetic credentials. Read-only live checks and bounded live completion diagnostics are identified separately; both keep configured credentials in memory without exposing them.

## Interactive Discord panels and document export (2026-09-17)

- Branched clean `909264c` to `feat/interactive_discord_panels`. Added an independent keyless panel tool, persisted action definitions, native Components V2 presentation, owner-only button/dropdown ingress through the shared interaction runner, and single-file document export into existing artifact delivery. No workspace/image grant is implied and no attachment toggle was introduced.
- **134 focused backend tests passed**, including 23 new panel/export cases plus slash, ordinary delivery, runtime and snapshots. Synthetic tests cover exact owner/application/message/channel checks, application changes during acknowledgement, revoked grants, expired/unknown/unconfirmed actions, dropdown choices, restart persistence, duplicate suppression, busy admission, operator cancellation, provider-request retry without replay, ordinary and slash presentation, automatic full-answer attachments, preserved canonical transcript text, pinned owned exports and cross-turn artifact refusal. No live Discord panel was posted or clicked for these tests.
- **16 modern workbench browser tests passed**, including the independent capability/preview, existing draft protection, configuration editing, trajectory and artifact inspection. Inspected the captured gold-accent preview. TypeScript/Vite production build, Ruff check/format and diff checks passed. The legacy frontend was not modified.
- Broad backend regression run: **1,150 passed, one skipped, one pre-existing failure** (two dependency warnings). The remaining baseline failure is `test_five_attempts_and_three_missing_receipts_stop_without_work`: base `909264c` already uses `ACK_ATTEMPTS=30` and `ACK_RETRY_DELAY=0.090`, while its test expects five. This task preserves those existing acknowledgement settings; reconciliation remains separately scoped. After the final application-identity guard, the focused 134-test set passed.
- Created a consistent full pre-deployment snapshot through the runtime maintenance API: `20260917T001544994462Z-dfc57b2e21c2`, 1,012 files / 1,363,849,447 bytes, source `909264c1b055f65b94b4cc55fb64ef584a069582`. The API stopped/joined writers and resumed the existing runtime. Snapshot metadata is outside source Git; the backup receipt is `$HORTATOR_DATA_DIR/logs/interactive-panels-backup.json`.
- Read-only pre-deployment checks found no active provider requests. Loki had document/web/slash/global-memory grants, no workspace or image-generation grant. Hortator had its existing richer grant set. Live Discord rendering/click acceptance remains an owner test; provider/Discord behavior above is controlled transport evidence. The standard clean-branch refresh records final deployed identity in `$HORTATOR_DATA_DIR/logs/next-feature.json`.

## Council inspector roster and complete result paging (2026-09-15)

- Read-only diagnosis of turn `turn_2648490b3e424ac9b831`: event #32762's bot list
  was truncated inside Ada's saved context. The stored result was also only the
  first 50,000 serialized characters, so workspace paging could not recover the
  roster. The turn used 32 tool calls, 11 missing-ID failures and 15 successful
  inference requests in approximately 145 seconds; there was no provider failure.
- Added a separate model-facing roster/status view, explicit bot configuration
  versus context requests, exact-ID discovery feedback and native inspector
  result paging. Complete redacted inspection evidence is saved before returning
  a continuation, including the final bytes. Existing dashboard/API/command views,
  configured grants, prompts, memories, checkpoints and credentials are preserved.
- **192 tests passed** across council inspector, tool feedback, security, version,
  reply protocol, agentic runtime, HTTP evidence, plugins, runtime and runtime
  feedback. The new cases cover an oversized first-bot persona/summary, all roster
  members, detailed configuration/context separation, exact multi-page Unicode
  reconstruction, missing-ID repair, private evidence redaction, native handles
  after prompt omission, complete validation and owner/bot/channel/turn/current
  source-grant enforcement. These are isolated fixtures, not live model acceptance.
  Ruff check/format and diff checks passed; two existing dependency deprecation
  warnings remain.
- Running the pure roster projection against the current read-only database
  returned all eight bots in **2,861 serialized characters**. No inference or
  Discord message was sent for validation, and no live notes were corrected.
  Historical evidence already discarded by the old truncation is not recoverable.
- Deployment uses the ordinary committed-source shared-Screen `--refresh` workflow;
  its external `logs/next-feature.json` receipt records dashboard/server identity
  verification after the build. No branch push is part of this task.

## Standalone simulated-tool laboratory (2026-09-15)

- Extended only the standalone Featherless tester, its report generator and documentation/tests. Production prompts, plugins, bot configuration, notes and runtime remain unchanged. The new tool mode uses isolated JSON notebooks and fake web/email receipts; actual inference calls use the existing credential read-only.
- **32 targeted tests passed** covering previous tester behavior, all five memory aliases, explicit usage and aggregated validation, replacement/deletion/read-back, native tool IDs and reasoning continuation, merged/separate system-layer layouts, fake-only web/email effects, text-shaped call rejection, partial SSE evidence, retry without tool replay (including HTTP524), HTML/control-unit escaping, estimated/failed-attempt token accounting, matched comparison scopes, standalone controls and disclosed study exclusions. Ruff and diff checks passed. The tester defaults to Hortator's merged system layout and empty-object usage schema wrapper; explicit alternative flags preserve the initial laboratory requests and support controlled comparisons.
- A local Playwright check opened the self-contained HTML at 390×844: document width remained 390 pixels, model filtering hid nonmatching cases, and the screenshot was visually inspected. No dashboard build or council restart was needed.
- Live study artifacts are stored outside source Git at `/home/codexy/.local/share/hortator/benchmarks/20260915-tool-calling-study/`. The roster uses bounded filtered discovery and individual metadata, including popularity/availability snapshots. An initial interleaved-model exploratory pass hit the account's explicit four-model-switches-per-minute 429 response; it was interrupted, retained with a disclosed exclusion, and replaced by serial model blocks. Subsequent study results and interpretation belong to the report and dated evidence below, not assumptions based on that aborted schedule.
- Completed the owner-approved 16-model study: **500 tool cases**, **1,422 started inference attempts** and 14 additional requests cancelled before a local slot. The matched baseline is **85/128 complete workflows**, with nine models passing all eight tasks. Mythos also passed 8/8 with all tools exposed. TURBO/JonathanColetti missed strict workflow steps while making valid calls; focused short-guidance repairs passed. These short tests do not establish universal reliability or statistical significance.
- Kimi performed its native tool operations but omitted the final completion boundary. A fresh no-tool `Reply with OK.` control reproduced visible `OK` with missing/null `finish_reason` in both thinking-enabled SSE and JSON; thinking-off completed plain text but failed the native-tool controls. Four other candidates (OBLITERATUS, Gemma26, llmfan Gemma31 and Gryphe Gemma31) failed the tested repair settings, usually returning text-shaped calls. Official Gemma31 passed. All original errors, partial evidence and model outputs remain recorded; no production parser was relaxed.
- Buffered Mythos evidence exposed the supplied `System message must be at the beginning.` HTTP400 behind a generic SSE `bad_request` in the separate-system/thinking-off setup. Merged layers admitted the request but did not make thinking-off execute tools. Low-effort controls worked; high-effort outcomes were mixed and include a real HTTP524 timeout. That exposed a standalone retry omission, now fixed for all 5xx and shared with no-tool tests. A fresh live replay retried after HTTP503 but received capacity errors twice; **524 recovery is verified with a controlled transport, not claimed live**.
- `report.html`, `findings.md`, `study-summary.json`, exact per-case prompts/results, isolated notebooks and private request evidence are complete in that external study directory. Reasoning counts in this sample are labelled cl100k estimates or unavailable, not fabricated upstream counts. New source hashes are captured at module import; `selection.json` discloses the earlier long-lived-process/disk-hash limitation. The report keeps the matched baseline separate from tuning, folds individual records and preserves standalone controls. Final browser checks cover 16 matrix rows/500 case records, filtering, mobile overflow and JavaScript errors; no provider tests remain running.

## Footer token counts (2026-09-15)

- Added reasoning/thinking, completion and total placeholders to the existing per-bot footer configuration and modern editor. Reported counts take precedence; deterministic cl100k_base text estimates carry `~`. Missing reasoning is `none`, explicit upstream zero remains `0`. Estimates are separate from billing, context calibration and raw usage. No existing template, bot setting, prompt, memory or credential was changed.
- **74 targeted backend tests passed** across token estimation, ordinary footer delivery and slash requests. Cases cover explicit zero versus absence, malformed counts, reported aliases, full reasoning fields/inline text, mirrored reasoning, opaque payloads, image-base64 exclusion, tool arguments, deterministic fallback counts, SSE/buffered responses, off-thread tokenization, private-text isolation, and selecting only the final request after completed tool rounds.
- **114 provider/context regression tests passed**, covering parser behavior, retries, private diagnostics and responsiveness. Two existing FastAPI/Starlette dependency deprecation warnings remain unrelated.
- **One Playwright workbench test passed** on isolated port 18332: insert all three placeholders, check sample values and the missing-reasoning explanation, save/reopen the bot, and preserve other bot/settings. Screenshot inspected; legacy sources unchanged. TypeScript/production build, Ruff/formatting and diff checks passed. These tests use controlled transports; no diagnostic provider call or Discord message was sent to validate the feature.

## Editable prompts, per-bot clean slate and Unicode responses (2026-09-15)

- Branched the clean `feat/next_feature` checkout to `feat/prompt_layer_controls`, without pushing. Added persisted runtime prompt templates/roles, per-bot layer switches and overrides, actual assembly metadata, and modern-only library/editor controls. Existing prompts, bot settings, capabilities and provider JSON are preserved. Empty/all-disabled requests and incomplete compaction source wrappers fail explicitly without silently dropping history. See [PROMPTS.md](PROMPTS.md).
- Read-only diagnosis of request `req_d2eff3266896407aa984` / turn `turn_3f59ea67c2384541aae6` (events #31238–31241) found a first-token event followed by a raw UnicodeEncodeError and no request.failed record; restart subsequently marked its request interrupted. Last retained response progress was 42 SSE frames / 10,082 bytes; the precise offending later frame was not saved. Controlled reproduction demonstrates UTF-16 surrogate failures in response retention and a secondary failure when malformed evidence is serialized to SQLite. Valid split emoji pairs now join by streamed field; malformed final scalars produce explicit response-format evidence with escaped code units, no broken failure ledger or circuit penalty. JSON-escaped malformed tool arguments are rejected before execution with complete usage feedback.
- The owner clarified that **Forget everything before now** preserves private/global notes and does not restore snapshots. Added the red confirmed Control-tab action, target-only cancel/join, persistent per-bot/channel cutoff, history/backfill/reply-preview filtering and effective-cutoff restoration with explicitly selected snapshot contexts. New slash invocations stay fresh; pre-reset pending acknowledgements cannot start old work. No live bot was reset, no memory was erased, and no provider completion or Discord message was sent for these tests.
- Final focused regression groups: **161 tests passed** across prompt controls, Unicode/tool feedback, context responsiveness, addressing, private global notes, snapshots and concurrency; **99 tests passed** across vision, clean-slate controls, prompt templates and slash execution; **111 tests passed** across prompts, compaction allowances and Unicode/tool feedback (overlapping groups). Controlled transports only. The fresh-image-after-compaction regression found by the broader run was fixed and the vision group passed afterwards.
- **16 Playwright tests passed** on isolated port 18331: one new end-to-end prompt/override/reset test plus all 15 workbench cases. Verified save/reopen, per-bot isolation, confirmation cancellation, persistent cutoff, roles, JSON/draft protection and existing controls. Ruff, TypeScript/build, formatting and diff checks passed. Legacy sources remain unchanged.
- Full-suite baseline run: 1,075 passed, one skipped, two failed. One was the fixed fresh-image regression above. The remaining pre-existing mismatch is `test_five_attempts_and_three_missing_receipts_stop_without_work`: the base commit already sets `ACK_ATTEMPTS=30` / `ACK_RETRY_DELAY=0.090`, whereas its test and standing notes expect five / 0.025. This task preserves the existing runtime retry settings; reconcile that operator tuning separately. Two dependency deprecation warnings are unrelated.
- Final deployment uses the committed source, dashboard rebuild and shared-Screen refresh. Actual runtime/build identity and unchanged pre-existing configuration checks are recorded privately under `$HORTATOR_DATA_DIR/logs/prompt-controls-deployment.json`; inspect startup identity for current state rather than treating this dated entry as current Git state.

## Explicit compaction allowance and Featherless tester (2026-09-15)

- Added optional per-profile `compaction_max_tokens` to the shared schema/API and modern dashboard. It sends a dedicated native `max_tokens` only for compaction; blank keeps provider-default behavior. Saved generation JSON and formerly ignored compaction JSON caps remain unchanged. Batch planning reserves output space, while incomplete/oversized summaries preserve the old checkpoint. Console/request diagnostics identify the actual cap and policy.
- **172 targeted backend tests passed**, covering compaction limits/planning, generation isolation, streaming/buffered requests, retries, private diagnostics, console rendering, context responsiveness and the standalone tester. The tester's 13 cases include filtered bounded discovery, unit-aware concurrency/cancellation, token filler, raw upstream errors, reasoning/TTFT accounting, warm-up polling, availability flags and SSE capacity retry evidence. These use controlled transports, not production inference.
- **One Playwright test passed** on an isolated port-18000 fixture: set/save/reopen/clear the compaction cap and preserve SSE, native vendor JSON and image budgets. Ruff, TypeScript and dashboard build passed. No legacy frontend changes.
- The owner authorized live standalone Featherless measurements while the account was vacant. Evidence is outside Git under `/home/codexy/.local/share/hortator/benchmarks/`, particularly `20260915-first-round`, `20260915-context29000` and `20260915-context32000`. Tests use the new script, not live bot turns: no notes/checkpoints/configuration/Discord messages were changed. The plan reported 32,768 context tokens and four concurrency units; selected Qwen27B variants cost two units, Kimi and Llama70B four.
- Short-prompt streamed results measured roughly 19–20 TPS for Qwen variants, 18.9 for Huihui Llama3.3-70B and 9.8 for Kimi-K3, with substantial TTFT/capacity variability. Native thinking-off requests with explicit 512-token output allowance completed near 29K and 32K input for official Qwen, Huihui Qwen and Kimi. These are bounded text-only probes, not guarantees for tool-heavy council contexts or image input. Official gated Llama3.3 required Hugging Face authorization; no account permission was modified. Models reporting no live/recent worker answered warm-up probes, so metadata alone did not establish an actual cold start.
- A reasoning-enabled Kimi-K3 probe (29K input, native thinking on plus reasoning_effort high, max_tokens 2,048) returned reasoning and answer text but `finish_reason: null` in both SSE and buffered JSON. Raw evidence under `20260915-reasoning` confirms this upstream completion-boundary omission; the tester retains both outputs as unconfirmed, rather than labelling them complete or treating it as a network outage.

## Per-bot image inputs and Featherless diagnostics (2026-09-15)

- Created `feat/bot_image_inputs` from the clean post-merge `feat/next_feature` checkout. Added the default-on `allow_images` capability to the shared schema/API and modern editor. Off skips the bot's automatic downloads and excludes shared cached pixels, with explicit metadata-only guidance across tool rounds and a provider serialization guard. Other bot/profile records, memories and image files are not rewritten. Legacy frontend remains frozen.
- **116 backend tests passed**: bot image controls, vision, image preprocessing, context responsiveness, provider and slash behavior. New cases exercise old-record defaults, API persistence, two bots sharing a profile with opposite settings, stale image-plan exclusion across rounds, create/edit intake without downloads, and rejection of unexpected wire image parts. Provider and Discord transports in these tests are mocked.
- **One Playwright test passed** on the isolated port-18000 fixture: toggle off, save, reopen, toggle on, and verify the shared profile and other bot remain unchanged. Ruff, TypeScript and the production dashboard build passed.
- Separately, the owner authorized bounded live Featherless diagnostics after stopping the experimental bot. The original compaction request (no pixels) rendered successfully at their debug endpoint with **29,655 input tokens**; their plan endpoint reported **32,768**. Buffered replay without an output cap returned the same generic HTTP 400 `bad_request`. Adding only a diagnostic `max_tokens:32` admitted that request (29,655 input / 32 output, intentional `length` termination). A tiny thinking-off request worked both with and without a cap; halving the transcript also worked without a cap (13,565 input / 522 output, `stop`). Evidence points to output/default-budget handling near the endpoint's context ceiling; their generic error does not disclose its exact internal default allocation. No diagnostic completion was saved as a bot summary, sent to Discord or used to change live configuration.
- The apparent compaction loop had **1,163 shared channel messages**, no completed compactions and checkpoint zero, with repeated upstream rejections followed by cancelled attempts. Roughly 350K estimated tokens described the aggregate backlog, not one provider request. **Keep recent messages: 2** retains the post-compaction verbatim tail; it does not cap the imported history. The owner chose another provider to perform initial summarization. This feature leaves compaction output-cap policy, saved profiles and checkpoints intact.
- Deploy through the shared-Screen refresh after the source commit and only when no bot turn is active. External `logs/bot-image-inputs-deployment.json` records actual startup/build identities and configuration checks; no source push is performed.

## Console emphasis and eager acknowledgement retry tuning (2026-09-15)

- Continued the user's clean `dev/fine_tuning_discord_and_logging` branch after
  PR #41. The stated faster retry edit was not present in the checkout; it still
  had three calls/100 ms gaps. After requesting the intended values and proceeding
  with the stated assumption, changed deferral recovery to five calls/25 ms gaps
  while retaining the single 2.9-second window. Receipt recovery now has its own
  three-attempt constant so deferral tuning does not increase receipt polling.
- The owner rejected white timestamps and requested bolder color contrast.
  Timestamps are now bold soft blue, labels/scopes/severities bold, generic field
  labels teal and numeric metrics warm amber. Existing semantic scope/identity
  colors remain; model/profile values are blue and URLs light cyan. No changes to
  log text, field order, rounding, filtering or terminal/credential protection.
- Added inline explanations and a documentation table distinguishing initial
  acknowledgement, retry gaps, receipt lookup, final-answer delivery and total
  slash lifetime. The 30-second final Discord edit/upload timeout and 14-minute
  whole-task deadline were not changed; Discord's response token expires at
  15 minutes.
- **79 tests passed** across console, slash acknowledgement recovery, slash
  behavior and gateway notifications. Recovery coverage now includes four
  failures then success with exactly one model request, five failed deferrals
  followed by only three receipt reads, and duplicate-input suppression. Existing
  timeout/cancellation/identity/visibility/token-redaction tests remain passing.
  Ruff lint/format and whitespace checks passed. Network/Discord tests are mocked;
  no live test invocation was sent.
- Deployment uses the existing shared-Screen refresh after the source commit.
  External `logs/discord-tuning-deployment.json` records matching frontend/runtime
  identities, unchanged configuration/credential hashes and the actual timestamp
  color sequence in Screen. No source push is performed.

## Discord slash acknowledgement recovery and console contrast (2026-09-15)

- Created `hotfix/discord_slash_recovery` from the clean post-merge placeholder
  at `6444a7c` (image-intake PR #40). Read-only live inspection found six slash
  invocations in the preceding day: four sent, two failed; one failed before a
  turn was created because acknowledgement failed. This patch does not attribute
  that REST failure to a gateway reconnect without evidence.
- Implemented at most three transient deferral calls within one 2.9-second
  creation-based deadline, replacing the former single 2.5-second wait. Uncertain
  acceptance/Discord 40060 gets up to three bounded read-only original-response
  lookups. Only a verified deferred placeholder with matching visibility/identity
  permits model work. Existing provider retries, duplicate suppression, gates,
  TaskGroup ownership, cancellation and uncertain final-delivery semantics remain.
- Added staged acknowledgement/receipt diagnostics, HTTP/Discord codes, bounded
  redacted exception chains, available socket-close causes/latency and existing
  gateway supervisor retry delays. Slash final-answer/status-notice errors also
  name their REST operation. Tokens and request objects are never serialized.
  Console timestamps now use bright neutral ANSI white for gray backgrounds;
  normal scrollback, no-color output and scope/severity controls remain.
- **155 tests passed** across acknowledgement recovery, existing slash behavior,
  gateway notifications, console, Discord intake/dispatch, concurrency, provider
  retries and snapshots. New cases cover two quick failures then success, a real
  2.55-second acknowledgement, local timeout then confirmed receipt, Discord
  40060, three-attempt exhaustion, 401/403/expired/local refusals, stale initial
  windows, receipt timeouts/mismatches, cancellation during all three wait stages,
  and token-safe HTTP/socket cause evidence. One initial new-test assertion used
  a positional Store.events limit; corrected to the existing keyword-only API
  before the successful run. Two existing dependency deprecations remain.
- Ruff lint/format and whitespace checks passed. Discord/provider requests use
  controlled transports; no live test message or inference call was sent. The
  source commit is deployed with `hortator-next-feature --refresh` in the existing
  attached Screen. External `logs/discord-slash-recovery-deployment.json` records
  matching startup/dashboard identities and configuration/credential comparisons;
  credential hashes compare decrypted values so routine bot-ID re-encryption is
  not mistaken for a credential change. No source push is performed.

## Image intake: 64 MP and disclosed JPEG resizing (2026-09-15)

- Renamed the clean local placeholder to `hotfix/image_intake_limits`. The owner
  explicitly selected proportional resizing above 64 MP after clarifying that
  JPEG quality cannot reduce megapixels. Existing model/provider/bot settings are
  preserved; no changes to the retired workspace or source pushes.
- **240 regression tests passed** across image preprocessing, vision, Discord
  intake, workspaces, context responsiveness/compaction, addressing, gateway
  notifications, delivery, documents, security and slash ingress. **Two additional
  workspace import cases passed** for fresh/cached resized images: actual reduced
  dimensions, protected imports, source hash and `original_preserved: false` with
  the resize notice. Ruff lint/format and whitespace checks passed. The two
  existing dependency deprecation warnings remain.
- Conversion fixtures cover baseline/progressive RGB, grayscale and CMYK JPEGs,
  exact original-byte preservation within the ceiling, proportional resizing,
  EXIF orientation, quality reduction without another resolution change, truncated
  input refusal, converted-copy-only caching and model/console disclosure. Mocked
  gateway history/edit observations and a new cache instance reuse a persisted
  rejection with one download/warning. Refreshed URLs recover transport failures;
  old 20 MP rejections get one attempt under the new policy.
- A local check of the actual 8160 × 6120 JPEG (49,939,200 pixels; 1,794,998 bytes)
  preserved its exact bytes and dimensions. A real Pillow conversion of a
  synthetic 10,000 × 8,000 JPEG produced 8944 × 7155 (63,994,320 pixels), quality
  90, 1,002,358 bytes; the output passed image validation. These checks exercised
  the production ceiling, not just scaled test bounds. Evidence is local at
  `/tmp/hortator-image-preprocessing-check.json`; the inspection copy is retained.
  No live provider request or Discord test message was sent.
- Deployment follows the source commit through the attached shared-Screen
  `hortator-next-feature --refresh` workflow. Its external `logs/next-feature.json`
  receipt verifies matching dashboard/server identities. A separate external
  `logs/image-intake-deployment.json` records the settings comparison and live
  cache check without storing credentials in source documents.

## Original web HTTP evidence and provider request retries (2026-09-14)

- Branched the clean `dev/stable_all_sync_remote` checkout to `hotfix/http_evidence_provider_retries`. No source push or changes to the retired workspace. The owner's defaults are three additional attempts with ten seconds between eligible failures, separate from circuit recovery. Ordinary, slash and compaction calls share the request loop, retain completed tools, and obey cancellation/owning task deadlines.
- Targeted backend runs passed: **250** provider/retry/HTTP/console/runtime/slash/compaction/concurrency/security/snapshot checks, **131** additional streaming/diagnostics/formatting checks, and **127** additional integration checks (these groups overlap). One near-megabyte reading integration initially failed because duplicate HTTP body previews crowded the latest page out of a small active prompt. Removing the duplicate preview while preserving response handles fixed it; the affected scenario plus HTTP/fetched-document coverage passed **62 checks**. Final retry/HTTP/console checks passed **63 tests**, including direct console access to the original body and corrected retry queue timing. Two existing dependency deprecation warnings remain.
- Synthetic failures cover connection refusal/nested socket causes, interrupted SSE with private partial reasoning, HTTP 429/503, four-attempt exhaustion, nonretryable 400/401/413, cancellation during delay, the slash deadline, same-payload compaction and ordinary/slash tool execution exactly once. No live provider failure was induced, credit spent or Discord test message sent.
- HTTP fixtures cover 24 numeric statuses, original bodies/headers/reasons, duplicate headers, credential protection, missing/blocked redirects, capture limits/interrupted bodies, cross-channel read refusal, DuckDuckGo 202 challenge evidence with retained Brave results, and 7,000-character console URLs. Different severities retain field order, messages follow metadata, milliseconds have one display decimal, and full call IDs remain in expanded evidence.
- **One Chromium provider-editor scenario passed** against isolated test storage/build: 3/10 defaults, editable values, save/reopen persistence and unchanged circuit settings. TypeScript/Vite, Ruff lint/format, targeted frontend formatting and whitespace checks passed. Legacy source is unchanged.
- Deployment follows the source commit using the existing attached Screen `hortator-next-feature --refresh` workflow. Existing providers are explicitly updated through the authenticated control API using revision-checked partial saves; unrelated configuration is compared with a private predeployment hash inventory. Actual server/dashboard identity and provider-policy confirmation are recorded outside Git in `logs/http-retry-deployment.json`; no state restore or credential change is performed.

## Slash registration reconciliation and public default (2026-09-13)

- Read-only inspection of Loki's registered `/prompt` found that Discord omits `required: false` for the optional `private` parameter. The previous comparator treated this documented default as missing configuration and upserted the command every 60 seconds. The comparator now accepts precisely that omitted false default, still rejects malformed values/missing required fields, and preserves owned-command collision protections. `discord.slash_registered` denotes an actual registration write; invocations emit `turn.started` with `trigger: slash_prompt`.
- The owner requested public answers by default for sharing searches/news. Omitted `private` now means false, `private:true` remains an explicit per-invocation override, and the Discord option help/plugin description/documentation agree. Exact-owner authorization, notes isolation and existing bot settings remain unchanged. Updating old command help performs one upsert, then subsequent unchanged checks are quiet.
- **45 tests passed** across slash commands and application emojis. New coverage exercises omitted/explicit-public/explicit-private visibility through deferral, delivery and stored receipts; omitted Discord defaults across repeated syncs; genuine drift; malformed booleans; and one-time help migration. The initial run exposed an incorrect event-column name in two test assertions, corrected to the existing `kind` column before the successful rerun. Ruff lint/format and whitespace checks passed. Provider and interaction deliveries are mocked; no test chat messages were sent.
- Deployment uses the existing attached shared-Screen refresh after the source commit, rebuilding both dashboard stamps and runtime. The external `logs/slash-public-registration-deployment.json` receipt records live registration checks, saved-configuration comparison and startup/build identity after deployment; no push is performed.

## Application-owned emoji discovery (2026-09-13)

- Read-only live Discord inspection verified Loki's configured/authenticated/posting application identity (`1548576826778194011`) and its application-owned static `red` emoji (`1548579891820232704`). The existing `weirdo` echo was retrieved from Discord with unchanged answer text, posted by Loki without a webhook. The long diagnostic report used the normal truncated preview/full-response attachment path. No runtime application-emoji discovery existed; no verified `red` ID was being supplied to the model. The investigation sent no Discord messages and changed no credentials or bot settings.
- Implemented an ephemeral per-bot/application inventory, authenticated read before initial gateway connection, five-minute refreshes, bounded ordinary/slash prompt guidance and derived owner API metadata. Discovery failures name the operation/application/cause and local deadline where relevant, clear the affected inventory, and do not fail chat/provider health. Late results from replaced clients and cross-application cache reuse are rejected. Text delivery remains native Markdown, with mention suppression and code/escape semantics intact; there is no guessed shortcode replacement, new tool grant, emoji management or reaction tool.
- **146 distinct targeted backend checks passed**: the original 118-check emoji/formatting/slash/context/compaction/intake/typing/runtime run, then a 40-check emoji/security follow-up after derived API metadata and explicit discovery-deadline diagnostics were added (overlapping emoji cases). Coverage includes exact static/animated IDs, unavailable/deleted/stale inventories, ownership, replaced-client races, bounded large lists, invalid metadata, periodic single-flight refresh, TaskGroup cancellation, redacted failures, and model-to-Discord ordinary/slash content preservation. The security follow-up reports two existing dependency deprecation warnings. Scoped Ruff/format and whitespace checks pass.
- Work is on `feat/app_ability_send_custom_emotes`. Deployment uses the existing shared-Screen refresh after the source commit, with matching server/dashboard build metadata and unchanged stored configuration checked read-only. The loaded catalog is verified through authenticated bot metadata, without spending model credit or claiming a live rendered-message test. Deployment receipts remain in external logs. No push is performed.

## Per-bot timer disable (2026-09-13)

- **97 backend checks passed** across timer disable, addressing, slash commands, runtime and security suites. New checks cover zero accepted through the authenticated API, negative/null rejection, unchanged minimum send cooldown, ordinary human/bot/historical input remaining observed without model work, idle evaluation ignored at zero, real human mentions/replies still delivered once, slash owner/idempotence checks at zero, failed directed turns not automatically retried, explicit compaction and restoration of positive scheduling. `!interval <bot> 0` preserves cooldown; positive values retain the command's existing combined update.
- **One Chromium scenario passed** against the isolated port-18000 fixture and `/tmp/hortator-timer-web` build: native minimum zero, negative input refused, timer-off guidance, save/reopen at zero, inventory `Off`, positive re-enable and unrelated settings/grants preserved. The first test attempt raced login completion; waiting for the authenticated page fixed the test setup. Production TypeScript/Vite, scoped Ruff/Prettier and whitespace checks passed. The backend reports the two existing dependency deprecation warnings.
- Source work is on `dev/testing_new_snapshot_memory_loki_plugins`. Deployment uses the existing shared-Screen `--refresh` procedure after the source commit; actual matching startup/dashboard identities are recorded by its external `logs/next-feature.json` receipt. No source push or implicit change to Loki/other bot intervals is performed. Automated provider/Discord calls are mocked; live bot behavior after opting into zero remains owner acceptance.

## Companion slash ingress: stage 3 (2026-09-13)

- Full Python suite: **896 passed, one skipped**, and one old universal-tool test failed because it assumed every plugin was model-callable. Updated that test to cover `model_tool` plugins; input capabilities are independently tested as forbidden model calls. The affected feedback/slash suite then passed **78 checks**, covering the corrected case. Together, **897 distinct backend checks passed**; the optional external package-download check remains skipped.
- Slash tests use the production registry bridge and mocked Discord/provider transports. They cover owner/command/application checks, disabled defaults, inherited provider/tool execution, global-memory provenance, no ambient channel history, shared concurrency/stop/deadline handling, token and reasoning containment, uncertain delivery, individual command ownership, server-added metadata and bounded Unicode failure receipts. Independent review found and verified the failure-receipt bound fix.
- **One Chromium slash-setup scenario passed**, alongside the earlier two snapshot and three global-memory scenarios (six feature browser checks total). The slash test uses an isolated API and synthetic registration metadata; it does not install or invoke a live Discord application. Production TypeScript/Vite, scoped Ruff/Prettier and whitespace checks passed.
- Deployment follows the final source commit: preserve an offline pre-feature archive, rebuild/restart in the existing attached Screen, verify startup/build identity and capture a current baseline with the new facility. Actual deployment receipts belong in external runtime logs; these tests never restore live state. Existing bot/provider/profile configuration and new-plugin off defaults are checked after deployment. Owner portal installation and a live Loki `/prompt` remain acceptance steps.

## Private cross-channel global memory: stage 2 (2026-09-13)

- **86 backend checks passed**: 34 global-memory tests and 52 existing memory, plugins, security and context regressions. They verify off-by-default grants, same-bot cross-channel sharing, separate bot/channel stores, strict quota validation, 5% consolidation headroom, usage/error guidance, authenticated owner endpoints without a channel prerequisite, cancellation and source provenance.
- **Three Chromium scenarios passed** on an isolated fixture runtime: create/read/replace/delete, quota fields and grace warnings, disabled-plugin owner editing, note drafts across tabs/navigation, and pending-save destination protection. TypeScript/Vite and scoped Ruff passed. No legacy dashboard files changed.
- Independently extracted stage 1 commit `862a638` into a temporary archive and passed **54 tests**, including its 16 snapshot cases plus security, concurrency and backup operations. This verifies that the first rollback point does not depend on unfinished global-memory/slash code.
- Following a harness interruption, re-inspection confirmed the working branch/files and the existing attached Screen listener survived. Runtime remained on stable `7b6cb1cf6b99` throughout these tests. No live notes, bot grants, provider settings or secrets were changed.

## Experiment snapshots: stage 1 (2026-09-13)

Branched clean stable `7b6cb1cf6b999c739270b54fa8a30748196f8acb` into `feat/slash_snapshots_global_memory` for the owner's three-stage request. No main changes or pushes. Existing live configuration, notes and credentials remained untouched during implementation.

- **73 backend checks passed**: 16 new snapshot tests plus 57 operations, security, concurrency, agentic API, site-preview and version regressions. Coverage includes source/schema incompatibility, payload/hash/key validation, quota-scoped restoration, recovery capture, full-restore session revocation, persistent pause, same-task Kernel replacement, request draining, repeated cancellation, transcript-anchor checks and interrupted file-swap recovery with durable flush ordering.
- **Two Chromium checks passed** for the modern snapshot page using isolated fixture data and mocked operation receipts: named capture, notes-only defaults, explicit confirmation, independent resume, incompatible-version refusal and protected drafts. These browser mocks do not prove a live restore; backend tests execute actual restores on temporary stores.
- TypeScript/Vite built to `/tmp/hortator-three-features-web`; scoped Ruff and `git diff --check` passed. The production assets/runtime were not rebuilt or restarted during this stage.

## Shared Screen recovery shortcut (2026-09-10)

The owner reported accidentally closing Screen. Inspection found no `hortator` session and no listener on port 8000; the other named Screen sessions were left alone. Added the local `hortator-start` fast action, using the existing verified process/shell inspection helpers, user Screen configuration, login Bash and external runtime launcher. It does not initialize data, switch branches or restart an already running server. Ruff formatting/lint, Bash syntax and whitespace checks passed. Recovery and repeated-invocation PID/health checks are recorded after execution in the external `logs/screen-start-verification.json` receipt; no live Discord test messages or configuration mutations are involved.

## Dense desktop workbench and frozen legacy dashboard (2026-09-09)

Continued the clean `feat/next_feature` checkout from squash commit `7937e8842181`. The active frontend now uses compact Dark+ inventories and docked/maximizable editors. All 16 files copied into `web/src/legacy/` were compared byte-for-byte against that baseline and match; the active frontend imports no legacy UI modules. Both HTML entries build through Vite and use the unchanged Python API, authentication and external data. No backend code, migrations, provider settings, bot activation or private memories were changed by this task.

- **44 distinct browser/build checks passed** against the isolated Playwright fixture runtime on port 18140. The initial complete run passed 39 checks (25 frozen-dashboard scenarios, two build-metadata checks and 12 workbench scenarios). After the final draft/schema/thread fixes, 16 of 17 modern checks passed; the remaining test looked for an identity field while the token-less fixture correctly opened its Discord section. Selecting Identity fixed that test, which passed on the focused rerun. No application fallback or changed assertion value was needed for that fixture correction.
- Modern checks exercise all navigation pages, build details, sorting/filtering, six bots and six providers at **1440×900 and 1280×800**, keyboard navigation, dock/maximize, real isolated API saves, native model JSON and SSE mode, provider User-Agent, upstream 401/local 502 separation, bot silence/footer fields, populated trajectories/private reasoning, context/notes, document revisions/downloads and workspace/job evidence. Screenshots of overview, bot/provider inventories and trajectory inspection were reviewed. Capability checkboxes remain 16×16 rather than shrinking inside dense rows.
- Added failure/concurrency checks retain malformed JSON across section changes and other field edits, offer explicit reset to current form values, protect note/channel and credential destinations, keep save/credential operations pending through fresh dashboard acknowledgment, retain thread-name drafts during delayed receipts, recover from schema-loading failure and keep Quick Open keyboard focus predictable. Tests use controlled responses and synthetic credentials; they do not send a live Discord message, create a remote thread or spend provider credit.
- TypeScript/Vite, scoped frontend formatting and `git diff --check` passed. An in-memory scan of changed source against the live encrypted vault found no credential matches. The legacy regression files are isolated under `web/tests/legacy/`; shared build metadata tests remain outside that directory. [DASHBOARD.md](DASHBOARD.md) records the parity inventory, frontend boundary and removal steps. Automated checks do not substitute for the owner's daily-use acceptance.

Deployment follows the final source commit with a stopped-runtime backup at `/home/codexy/.local/share/hortator-backups/20260909-dashboard-workbench` and `hortator-next-feature --refresh` in the existing attached Screen session. The external `logs/dashboard-workbench-deployment.json` receipt records the actual startup/build identity, route/asset health, Screen attachment, backup and post-start configuration/key/credential comparisons. The frozen UI stays available at `/legacy/` until the owner accepts removal. No push is authorized.

## Warning/error explanations and local deadlines (2026-09-09)

Read-only inspection of Dirac's incidents #15901–15905 and the preceding attempt showed HTTP 200 SSE compactions stopped at 120.024 and 120.023 seconds. The latter inspected response retained 5,516 frames, 53,156 private reasoning characters and 10,432 visible candidate characters. The provider setting was then 120 seconds; the operator subsequently changed it to 600. No diagnostic request, configuration change or memory edit was made by this task. Review covered application WARNING/ERROR emit sites and the previous 24 hours of retained incidents.

- `HORTATOR_REQUIRE_SANDBOX=1 uv run pytest -q`: **782 passed, 1 skipped**, two existing TestClient dependency deprecation warnings, 147.88 seconds. The skip is the opt-in public package-download test; real namespace/shell tests were required and passed. Full output: `/tmp/hortator-logging-full-tests.log`.
- The earlier focused provider/parser/discovery/console/compaction/typing run passed **132 tests**. Thirteen new regression cases exercise deadlines before headers and during SSE/JSON, retained private partial reasoning, unchanged provider health, real HTTP timeout phases versus local pool capacity, owner cancellation, compaction checkpoint retention/correlation, redacted callback failures, typing retry/throttling, separate channel incidents and visible runner/cleanup explanations.
- Ruff lint, format checks and `git diff --check` passed. No dashboard source or dependency changes are needed; the final dashboard build still follows the source commit so its version matches the restarted server.

Deployment uses the existing attached Screen session and a complete stopped-runtime backup. The external `logs/logging-improvements-deployment.json` receipt records the final startup/build identity, health, backup verification and configuration/credential comparison. Automated failures above use synthetic fixtures; no live provider failure or Discord message is deliberately generated to exercise the new logs. Existing runtime traffic resumes under the operator's saved settings. No push is authorized.

## Retained summary limits independent of reasoning (2026-09-09)

- Continued the user's clean `feat/compat_debug` from merged `0d89634` (PR21). The owner explicitly authorized omitting compaction's combined reasoning/output cap and removing the fixed 32,000 ceiling. Existing `summary_tokens` values now cap only retained text; saved profile JSON, reasoning settings, generation caps and activation/budget settings are preserved. No database migration, context reset, alternate compactor model or background batch API was introduced.
- **769 distinct backend checks verified** across the full run and focused rerun: the full suite had 767 passes, one optional public package-download skip, and two failures in image test fixtures that returned `SimpleNamespace` without request identity. Replacing those fixtures with the real `Completion` type yielded **50 passing image/compaction checks**. No production fallback was added to accommodate an incomplete mock. Two existing test-client deprecation warnings remain. The initial focused transport/runtime/console subset passed 116 checks.
- New tests cover compaction omission of inherited/override `max_tokens`, `max_completion_tokens` and `max_output_tokens`; unchanged generation wire fields and stored JSON; streaming/buffered reasoning retention; reported output usage much larger than the summary cap; absent usage remaining unknown; worker-thread summary counting; exact retained-text boundaries; full candidate/previous-checkpoint retention on overflow; incomplete upstream finish reasons; and a 65,536-token configured summary limit with context-relative validation. Existing multi-batch, cancellation, image, provider, privacy and delivery checks passed. Local text counts do not overwrite provider billing usage.
- **16 Chromium scenarios passed**, covering the new editor/card labels and 65,536 save/reopen flow, preserved generation/compaction JSON, context-relative rejection, mobile width, existing reasoning controls and dashboard trajectories. The new compaction scenario passed again after clarifying the card's separate **Generation output cap** label. Tests used isolated temporary data, port18124 and `/tmp/hortator-summary-ui-build`; the final mobile screenshot was inspected. TypeScript/Vite, Ruff lint/format, Prettier and whitespace checks passed. These checks make no live model/Discord calls.
- Stopped foreground PID2102591 in the existing attached `387556.hortator`, preserving window0 and Bash387558. Complete archive `/home/codexy/.local/share/hortator-backups/20260909-compaction-summary-budget` passed SQLite integrity, matching-key decryption of **20 encrypted entries**, and **317 file hashes** across all runtime stores/logs/host settings. The `.latest-requested` pointer was advanced. Changed-source scanning found no saved credential values.

Final deployment follows the source commit through `hortator-next-feature --refresh`. The external `logs/compaction-summary-deployment.json` records startup/build identity, health, schema ceiling removal, live compaction request metadata when present, and the post-restart configuration/credential comparison against this backup. Normal enabled-bot traffic resumes under the owner's settings; no paid test compaction is forced. No push is authorized or performed.

## Structured tasks, compaction responsiveness and council time (2026-09-09)

- Continued the user's clean `hotfix/asyncio_tyranny`, based on squash-merged `be7416e` (PR20). No branch transition or push. Existing bot/provider/model configuration, raised Hortator budgets, memory and transcript data were preserved.
- Read-only request evidence for failed Ada compaction #11890 (`req_85c24a0b95064ddbb374`): buffered `deepseek-v4-flash` on `AGENTROUTER_CARLITOSLOPEZ`, output limit 1,024, medium reasoning, HTTP200, `finish_reason=length`, zero visible characters, 1,024 output tokens and 1,024 reasoning tokens. Private diagnostic text was present and was not printed. The prior checkpoint was retained. The later `kimi-k3:cloud` request on Ollama completed with 981 output tokens and a usable summary. No operator limit/override was changed automatically.
- The successful large compaction had a **21.949-second** interval between compaction start and provider request start, coinciding with Discord heartbeat warnings. Source inspection found synchronous repeated prefix tokenization. An isolated offline replay of saved request `req_48accce7a790429696fb` used **767 messages / 497,337 transcript bytes**: old preparation made 767 tokenizer calls, took **21,258.66 ms**, and stalled a 5-ms ticker for **21,263.87 ms**. New preparation made one probe, took **78.39 ms**, with a maximum measured ticker gap of **14.01 ms**. Both selected all 767 messages. This conservative comparison excludes the old loop's repeated DB attribution work, uses no provider/Discord calls, and writes no live data. Timing depends on host load; it is not a throughput guarantee. The saved console traceback was truncated, so a full blocking stack was not reconstructed from that log.
- **754 backend tests passed, 1 skipped** (the opt-in public package-download test), in 164.33 seconds. Two existing test-client dependency deprecation warnings remain. Tests cover native grouped failure/cancellation, multiple preserved errors, immediate redacted background failure evidence, independent bot survival, shutdown finalizer/store ordering, cleanup failures, shell process-tree cleanup, context responsiveness, bisection and later-batch failure, cancellation during worker preparation, reasoning-only exhaustion and retained checkpoints. Existing provider, delivery uncertainty, human priority, publishing, vision and tool contracts passed. An AST guard rejects unowned application task creation and discarded gather errors. Earlier failures exposed and corrected shell cleanup cancellation; other fixture assertions were updated for propagated cancellation and local-time presentation.
- **26 Chromium tests passed** against isolated temporary storage on port18124 and a separate build in `/tmp/hortator-asyncio-ui-build`. Two timezone checks also passed after making screenshot capture wait for CSS transitions. A Los Angeles browser displays the Madrid council date across midnight while retaining the canonical UTC `<time datetime>` value; winter +01:00, another configured zone, unknown values and 390-pixel layout are covered. The mobile screenshot was inspected. TypeScript/Vite, Ruff lint/format, Prettier and whitespace checks passed. These are controlled tests, not live Discord/provider acceptance.
- Stopped foreground PID1908849 in the existing attached `387556.hortator`, window0, preserving Bash387558 and the user's attachment. Complete backup `/home/codexy/.local/share/hortator-backups/20260909-asyncio-timezone` passed SQLite integrity, matching-key decryption of **20 encrypted entries** and **315 archived file hashes**, including all eight runtime stores, logs and host settings. The `.latest-requested` pointer was advanced. An in-memory credential scan found no saved secret values in changed source files.

Final deployment follows the source commit using `hortator-next-feature --refresh` in shared Screen. The external `logs/asyncio-timezone-deployment.json` receipt records the resulting startup/build identity, health and configuration/credential comparison against the stopped backup. No task creates paid diagnostic completions, sends test Discord messages or changes council activation settings; resumed runtime traffic follows existing operator configuration.

## Brave/DuckDuckGo and first-call tool guidance (2026-09-09)

- Work continued on `hotfix/web_search`, based on the merged `50b16e1` source. No branch transition, push or bot-memory reset was performed. Current state must still be read from Git/API, not this dated entry.
- Read-only SQLite inspection of the eight hours ending at event #10837 (`2026-09-08T22:18:44.670396Z`) found **20 Dirac memory failures**, all missing `operation`; none were empty usage requests. One also violated the existing terminal-tool batch rule. The reported Hortator turn independently hit the `web_fetch` 1,000,000-byte download cap, a missing Brave key and a nonexistent `aa-data` workspace. That shell command never executed. Notes and command content were not copied into documentation.
- The full backend run passed **738 tests**, skipped one opt-in check and found one error in a newly written test assertion: it queried a jobs table absent from the workspace-only fixture. After correcting that assertion, all **106 search/feedback/workspace tests passed**. The subsequent console search-identity addition passed all **20 console tests**, for **740 passing distinct backend tests** across that run and focused reruns. The initial test formatting/table mistakes did not require application behavior changes. Existing dependency deprecation warnings remain.
- Search tests cover Auto after missing-key/401/429/timeout/empty/malformed/oversized/redirect responses; explicit engine selection; concurrent five-plus-five merging and provenance; partial/all-engine failures; challenge/unknown HTML; nullable Brave fields; streamed byte limits without Content-Length; cancellation; bounded structured output; bot/call overrides; full argument errors and secret separation. Guidance tests preserve notes on invalid writes, select operation-matching usage examples and refuse implicit workspace creation.
- Dashboard TypeScript/Vite build passed into isolated `/tmp/hortator-search-ui-build`. **Three Playwright tests passed** on port 18124 with temporary synthetic data: search settings and write-only Brave credential persistence (including mobile width), all operational pages, and populated trajectory inspection. Ruff lint/format, frontend formatting and `git diff --check` passed. These tests did not use production keys or generate live model/Discord traffic.
- A bounded, read-only **live DuckDuckGo** query for `Python documentation` through the completed adapter returned **five results** in approximately 611 ms, including the official Python documentation URLs. This proves the adapter worked from this host at that time, not that DuckDuckGo will never challenge later requests. Brave had neither a global nor Hortator override key at inspection, so live Brave validation remains pending operator credential entry. [WEB_SEARCH.md](WEB_SEARCH.md) records the exact dashboard/account steps.
- The existing attached Screen session `387556.hortator`, window `0`, was preserved while stopping its foreground server for a complete backup at `/home/codexy/.local/share/hortator-backups/20260909-web-search`. SQLite integrity, matching-key decryption of **19 encrypted entries**, and hashes for **216 archived files** passed. The archive includes all present runtime stores, logs and host settings; `.latest-requested` selects it. No model/provider settings, grants or memories were intentionally changed.

Final deployment follows the source commit using `hortator-next-feature --refresh`, rebuilding the production dashboard and restarting in the same Screen shell. The external `logs/next-feature.json` and `logs/web-search-deployment.json` receipts identify the final startup/build revision and configuration comparison; no future agent should infer live state from this entry.

## Intentional silence controls and scoped history reconnect (2026-09-08)

Continued the user's clean `feat/next_feature` placeholder from merged commit `31d8453` (#18). Read-only production evidence identified event **#9011** as channel `1546388539527397416` (`council`), retained in Dirac's contexts despite its current assignment to `random` (`1546674649532866640`). Configuration event #8985, before the incident, confirms that assignment. The neighbouring Ollama request `req_9fbe41a48f12470c95b3` completed with HTTP 200 and no error; its turn `turn_94a4a804f71347908c03` ended `silent` / `listen`. The warning was a reconnect candidate-selection issue, not evidence of that request failing.

- Full backend suite: **708 passed, 1 skipped** (the opt-in public package-download integration). New checks cover legacy/default/per-bot silence settings, preserving unrelated configuration, disabled schemas even at zero remaining rounds, action tools followed by ordinary text, complete denied-call usage/argument feedback, bounded repeated rejection, empty response failures and active-turn cancellation. History checks cover old room assignments, removed thread grants, wrong stored guilds, preserved old context/transcripts, scope changes during fetch, and real current-channel discovery/scope/history failures with stage and channel evidence. Provider/Discord transports are controlled fixtures; no live message or paid diagnostic completion was sent by these checks.
- **Three targeted Chromium scenarios passed** against isolated fixture storage on port 18122 and `/tmp/hortator-silence-ui-build`: silence checkbox default/save/reload/re-enable and desktop/mobile dimensions, preservation of another bot's settings, operational pages and populated trajectories. TypeScript/Vite, Ruff lint/format, full dashboard Prettier and whitespace checks passed.
- Stopped the verified foreground process in attached Screen `387556.hortator`, preserving window 0 and Bash. Full archive `/home/codexy/.local/share/hortator-backups/20260908-silence-history-scope` passed SQLite integrity, matching-key decryption of **19 encrypted entries**, and **175 file hashes**, including all runtime stores and host settings. The backup pointer was advanced at this check. No bot/provider/profile settings, memories or credentials were changed for this deployment; silence stays enabled until the operator changes the new per-bot capability.

Final deployment commits source before the shared-Screen `hortator-next-feature --refresh` build/restart. Inspect its external receipt and captured startup/build identities for the running version. No branch was pushed. Owner stress-test results remain live acceptance work, separate from the checks above.

## Discord application intake and Hortator cross-channel delivery (2026-09-08)

Continued the clean `feat/adding_composer` branch from squash commit `cf1a2be`. Read-only Discord inspection through Dirac's existing credential returned HTTP 200 for the reported Phoenix response in `random`. Its ordinary content and embeds were empty; `application_id`, `webhook_id` and Components V2 text were present. The existing room already allowed external bots. The response was absent from the ledger because intake unconditionally excluded webhooks and did not extract components. This was a local intake limitation, not a missing OAuth grant. No live message or paid provider diagnostic was sent for this check.

- Full backend suite: **687 passed, 1 skipped** (the opt-in package-download integration). After the final pre-send revocation classification and three additional routing checks, **37 focused intake/routing tests passed**. These include Phoenix-shaped and real discord.py component objects, nested/oversized payload bounds, partial edits, delayed duplicate creates, attachment preservation, historical overlap, deleted messages, revocation and human/owner impersonation boundaries.
- Routing checks cover room and channel IDs, granted observed threads, strict native replies, mention suppression, source-context separation, owner-only/keyless grants, complete argument feedback, artifact ownership, repeated/conflicting delivery keys and confirmed/failed/uncertain/cancelled outcomes. A complete mocked Hortator model/tool loop posts to the destination and then delivers its ordinary assistant answer in the original control channel. A grant revoked immediately before the network send is a definite failure. These are controlled transports, not live Discord delivery acceptance.
- **Three targeted Chromium checks passed** against isolated fixture storage on port 18120 and a separate dashboard build under `/tmp/hortator-intake-ui-build`. They cover the clarified Hortator control-channel labels, external-app explanation and plugin catalog, operational pages and populated trajectories. TypeScript/Vite, Ruff lint/format, dashboard Prettier and whitespace checks passed.
- Stopped the verified foreground runtime in attached Screen `387556.hortator`, preserving window 0 and its Bash. Complete archive `/home/codexy/.local/share/hortator-backups/20260908-discord-intake-routing` passed SQLite integrity, matching-key decryption of **19 encrypted entries** and **172 file hashes**, including all runtime stores and host settings. This precedes the additive message-source/outbox-routing migrations and new grant activation. The backup pointer was advanced at this check.
- Enabled the new global `discord_send` plugin and added only its grant to Hortator, as requested. An in-memory comparison with the stopped archive confirmed all **19 credential values unchanged**, every other configuration record unchanged, and Hortator's grant list as the sole modification to an existing record. The separate new plugin record defaults off on new installations. Activation evidence is retained outside source Git at `$HORTATOR_DATA_DIR/logs/discord-intake-routing-configuration.json`.

Final deployment uses a source commit followed by the shared-Screen `hortator-next-feature --refresh` workflow. The external receipt and captured startup/build identities identify the actual running release. Recent-history overlap is bounded to 100 messages; older previously skipped app results may need reposting. Hortator's owner/control-channel/thread/DM intake stays unchanged; the new tool is an explicit outbound action, not an invitation to converse in every channel. The owner performs live cross-post acceptance. No branch was pushed.

## SSE compatibility, profile transport mode and private capture states (2026-09-08)

Continued on `hotfix/providers_ext` after `6fa0df1`. The owner resolved AgentRouter access with its required User-Agent and then reported a `NoneType` failure after HTTP200. Existing ledger evidence contained six Featherless nullable-iteration failures and five AgentRouter nullable-container failures. A synthetic `data: null` replay reproduced the latter at the old `if key in packet`; `tool_calls: null` reproduced the former at its tool iteration. The original raw frame was not stored, so this establishes matching local failure paths, not the exact historical wire payload. Genuine upstream bad-request/capacity/timeout incidents remain separate.

- **651 backend tests passed, 1 skipped** in the full run (the opt-in public package-download test). The initial run found a pre-existing `/proc` existence/read race in the subprocess-cleanup test; the assertion now treats a disappearing child as successful cleanup, and all18 workflow tests passed separately. After the final content/reasoning field-path refinement, **108 focused provider/runtime tests passed**, including **49 new protocol/capture cases**. Coverage includes nullable frames/fields, BOM and split UTF-8, CR/LF/CRLF, multiline data, comments/keepalives, usage-only packets, indexed/interleaved tool calls, strict field errors, named upstream errors, truncated streams, lost trailers after completion, bounded redacted private frame evidence, deadlines/byte limits, local-error attribution and buffered generation/compaction without stream options. Existing success/failure/cancellation reasoning and console privacy tests passed.
- **Five targeted Chromium scenarios passed** with isolated fixture storage on port18118 and a separate `/tmp/hortator-sse-ui-build`: immediate per-model card toggling, matching editor state, preserved vendor JSON/usage/provider settings, mobile fit, request-specific missing-capture explanation, populated private reasoning, existing advanced-profile configuration and User-Agent behavior. The first new test used the wrong ARIA role for the existing checkbox component; correcting that selector made its retry pass. TypeScript/Vite, Ruff lint/format, Prettier and whitespace checks passed. Mock provider/Discord fixtures made no live completion calls.
- Read-only production inspection found the newest request without private capture at **2026-09-08T09:32:31.330029Z**, and the first captured request at **09:34:10.910521Z**. At the later check, AgentRouter had17 requests/0 missing, Featherless70/54 missing, and Ollama317/127 missing. Recent Ollama records contained native reasoning (lengths1655,2675,242 and6258 characters among the latest five), while one returned no reasoning text. No missing capture was newer than the deployment boundary. The old generic unavailable message therefore described historical requests; new diagnostics explicitly distinguish absence, active capture and provider-returned text. No history or saved reasoning was rewritten.
- Stopped the verified foreground server in the existing attached `387556.hortator`, window0, preserving its Bash and user attachment. Full backup `/home/codexy/.local/share/hortator-backups/20260908-sse-diagnostics` passed SQLite integrity, decryption of **19 encrypted entries** with the matching key, and **170 archived file hashes** across all existing runtime stores and host settings. Its pointer/restore instructions were updated. Deployment preserves all live model/provider/bot settings and the owner's current User-Agent; streaming controls do not automatically change saved modes.

Final build/restart follows the source commit through `hortator-next-feature --refresh`; the external `logs/next-feature.json` receipt and startup/build identities identify the running revision. Configuration and decrypted-secret comparisons against the stopped backup are performed in memory after restart. No push or paid provider/Discord validation was performed for this change.

## Provider User-Agent and discovery errors (2026-09-08)

Implemented on the user's clean `hotfix/providers_ext`, based on squash-merged `b64ce8b` (PR16). The previous discovery path raised a `ProviderError` with local status 502 and upstream `http_status: 401`, but retained neither the upstream body nor a discovery-failure event. Consequently the access line showed the local 502 while the dashboard's error text named the provider 401.

- **604 backend tests passed, 1 skipped** (the opt-in public package-download test); the initial provider/security/console subset passed 73 checks. New tests verify case-insensitive single User-Agent headers across discovery/generation/compaction, default restoration, per-provider isolation, unrelated-header preservation, validation before network execution, both HTTP statuses, credential/cookie filtering, bounded response excerpts, console evidence, transport/setup failures, HTML challenges, malformed catalogs and HTTP-200 error envelopes. An authenticated API test confirms an upstream 401 becomes local 502 without expiring the dashboard session or changing completion health.
- **Two targeted Chromium tests passed** against isolated fixture storage on port18116, with a separate build under `/tmp/hortator-provider-ui-build`. They cover User-Agent creation/editing/clearing, shared Advanced-header state, the existing credential flow, and an explicitly simulated provider-401/local-502 toast that keeps the user logged in. The mobile screenshot was inspected. TypeScript/Vite, Ruff lint/format, dashboard Prettier and whitespace checks passed. These tests do not call live providers or Discord.
- Two separate, bounded, read-only `GET /models` diagnostics against the configured AgentRouter endpoint used the saved key in memory, first with the HTTP client default identifier and then a browser-style User-Agent. Both returned HTTP401 and JSON `UNAUTHENTICATED` / `unauthorized client detected`, with no `cf-mitigated` challenge header. Neither call generated a model completion, changed saved configuration, or exposed credentials. These responses establish that the tested User-Agent substitution did not clear the current rejection; they do not establish which internal upstream policy rejected the client or reconstruct an old response body that was never stored.
- The verified idle foreground runtime was stopped in the existing attached Screen before deployment. Full archive `/home/codexy/.local/share/hortator-backups/20260908-provider-discovery` passed SQLite integrity, decryption of **19 encrypted entries** with the matching key, and **170 file hashes**, including all runtime stores and host settings. The backup pointer was advanced at this check. Existing provider/bot configuration is preserved; the User-Agent control does not choose or save an override automatically.

Deployment builds after the final source commit and uses the shared-Screen `--refresh` workflow; the external receipt and captured startup/build identities remain the source for current deployment state. No branch was pushed.

## Human reply priority and recipient attribution (2026-09-08)

Continued on the same `hotfix/bot_error` after deploying the ordinary-reply commit `eb5c40b`. Inspection found that the old prompt included a bare `reply_to` message ID without its author's identity, the scheduler treated another bot's directed human replies as unseen triggers, and personal cooldown waits held the shared channel send lock. The user's recent Dirac/V reply links were present in the ledger, so this was missing recipient assembly rather than missing Discord references.

- Full combined backend suite: **586 passed, 1 skipped** (the opt-in public package-download integration). After adding explicit restart-recovery checks and decoding addressing for transcript API consumers, **60 focused addressing, provider-diagnostics, runtime and gateway checks passed**. Ruff lint/format and whitespace checks passed. These tests use controlled Discord/provider transports and do not send live messages.
- New checks cover human mention/reply bypass of both 120-second timers, automatic Discord reply targeting, no peer wakeup from directed human input, bot/webhook/quoted/historical exclusions, duplicate handling, same-channel reference lookup, missing parents and reply identity after compaction. They also cover pause/offline/circuit/retry/hourly barriers, selection ahead of routine work for a free global slot, independent room delivery while another bot waits on cooldown, stale-draft replacement, new input during generation, preserving an in-flight Discord send, one-time failed priority and durable claims after store reopen. Hortator still requires the exact human owner.
- Partial running diagnostics become `interrupted` on recovery while retaining their last captured reasoning; completed diagnostics remain completed. The preceding dashboard trajectory test and production build cover the private diagnostic view; this follow-up changes backend addressing and scheduling, with a fresh production build required after its final commit.
- Read-only live observation after the ordinary-reply deployment recorded **101 completed provider requests** (Dirac 55, V 40, Hortator 6), two request timeouts and six cancellations at the time of inspection. The two failures were `TimeoutError`, not the previous malformed reply-tool protocol. This is evidence of current traffic under the earlier reply fix, not a live acceptance claim for the new human-priority behavior or a promise of provider availability.
- Before the addressing migration, the verified idle foreground process was stopped in attached Screen `387556.hortator`, preserving Bash/window and viewer attachment. Complete archive `/home/codexy/.local/share/hortator-backups/20260908-human-addressing` passed SQLite integrity, matching-key decryption of **17 encrypted entries**, and **168 file hashes**. It includes all eight runtime stores and host settings. The backup pointer was advanced at this check. No bot/provider/profile settings or private memories were changed by this implementation.

Final deployment uses a clean branch commit followed by `hortator-next-feature --refresh`; inspect the external workflow receipt and startup/build identities for current state. The owner performs live conversation acceptance. No source branch was pushed.

## Ordinary replies and private provider diagnostics (2026-09-08)

Implemented on the user’s existing `hotfix/bot_error`, based on merged commit `94e56db`. Models now answer through ordinary content; silence and action tools remain. Attachment preparation contains no answer text, and obvious legacy wrappers are withheld with one bounded text-format repair. Private reasoning capture is separate from model/Discord inspection and remains credential-redacted.

- Full backend suite: **565 passed, 1 skipped** (the opt-in public package-download test). Checks include the real isolated image compression/export/attachment path, ordinary string/text-part replies, native continuation, terminal/argument repair, silence, repeated wrappers, budgets, footers, private diagnostic auth boundaries, failed/cancelled partial reasoning, and independent console evidence pages. After the final diagnostic read-limit/error-classification changes, **26 provider/diagnostic checks passed**; the preceding console/diagnostic subset passed 34 checks.
- The production dashboard build and targeted Chromium trajectory test passed against an isolated temporary API on port 18000. The test opens retained provider reasoning alongside request bodies, tool results, delivery and compaction. Ruff lint/format, dashboard Prettier and whitespace checks passed. These checks do not send Discord messages.
- Read-only production evidence: event #2061 was an HTTP-200 `bad_request` envelope with no named invalid field and no generated content. The request ending at #2068 had `max_tokens: 2048`, 2,230 input tokens, 2,002 reported completion tokens and `finish_reason: length`; its 32K context was not exhausted. The original implementation counted the invalid request against shared provider health and discarded provider reasoning before persistence.
- Four deliberately bounded live diagnostic POSTs to the configured Featherless endpoint used a synthetic prompt and a 128-token cap, with no Discord delivery or configuration writes. The new silence/memory tool set with Dirac’s saved `chat_template_kwargs.enable_thinking: false` returned normal text (`stop`, one completion token) on retry; the first attempt reported `capacity_exhausted`. Omitting the native thinking object also completed (47 tokens), while the no-tools variant timed out at 35 seconds. These results demonstrate acceptance of the new schema and the saved thinking setting, not full council acceptance or a uniquely identified cause for the earlier generic rejection.
- Before deployment, the existing Screen server was gracefully stopped without detaching its viewers. Complete snapshot `/home/codexy/.local/share/hortator-backups/20260908-reply-protocol` passed SQLite integrity, matching-key decryption of **17 encrypted entries**, and **165 file hashes**, including all current runtime stores and host settings. `.latest-requested` points to this archive. No saved operator bot/provider settings were changed by this hotfix.

The subsequent human mention/reply scheduling and addressing work is recorded above and remains on this same branch. Inspect the running startup identity and workflow receipt for deployment state.

## One-command branch/build/Screen workflow (2026-09-08)

Implemented on the user's clean local `feat/next_feature` placeholder after merged commit `294a164`. The new command preserves the user's practice of renaming that placeholder before publishing; it does not push or manufacture a merge commit.

- **18 focused tests passed** in `tests/test_next_feature.py`. Real temporary repositories cover fresh/reused placeholders, preserving an older placeholder under an archive name, exact squash-head verification, extra unmerged commits, dirty tracked/untracked files, divergent main, another worktree owning main, and concurrent checkout changes. Test pushes target only a temporary bare repository, never this project's remote.
- Worker tests verify dependency/build/start ordering, mismatch refusal, interruption reporting and lock release. A subprocess timeout test confirms a spawned process group is stopped. A real, separately named GNU Screen test verifies Ctrl-C stops the intended test process while preserving its Bash, and an unrelated foreground command is refused. The shared production Screen session is not used by those tests.
- Bash syntax, Ruff lint/format and whitespace checks passed. Read-only live discovery correctly identified the existing shared Screen Bash/window and foreground Hortator PID without `screen -Q` or reading unrelated process environments. GitHub CLI confirmed the exact published head and squash commit of PR13, validating the selected merge-evidence fields against the real API.

The local installation links `~/.local/bin/hortator-next-feature` to its tracked shell entry point. A successful external run writes the selected branch/commit and health/build verification to `$HORTATOR_DATA_DIR/logs/next-feature.json`. Final feature deployment uses `--refresh` after committing; the normal post-merge mode must refuse this feature until its PR is actually merged. Inspect that receipt and the startup version for current deployment state rather than treating this dated record as a rolling handover.

## Automatic remote publishing and deep console inspection (2026-09-08)

Implemented on `feat/document_generation_and_sync_v2`, continuing the user's merged baseline and the continuity repair below. No source-repository push or main-branch implementation was performed.

- **514 backend tests passed**, including 65 receiver/worker/integration checks and 19 console checks. Publishing integration uses real local and receiver Git repositories, immutable asset trees and an HTTP test server; only the SSH hop is substituted in those tests. Cases cover explicit creation, missing-site edits, permanent ownership, path collisions, split assets, paged reads/edits/restoration, public-source copying, automatic queues, grant revocation, receipt loss, interrupted reservations, retries, backup recovery and remote-ahead restored data. Transport tests exercise bounded stdout/stderr, timeout/cancellation cleanup, memory-only SSH identities, strict host pins, symlink refusal and hostile Git environment isolation.
- **18 dashboard browser tests passed** on an isolated fixture at port18112 with its build under `/tmp/hortator-publishing-ui-final-20260908`; production configuration was not used by that suite. The mobile screenshot was inspected. The UI distinguishes global destination/automation settings, local bot overrides, planned versus confirmed URLs and pending/current revisions. TypeScript, Ruff, Prettier and whitespace checks passed.
- Console tests use stored events/jobs/requests and a real PTY. `T`/`P` cycle independently through concise, JSON and paged stored evidence; `[`/`]` select incidents and `n`/`N` navigate pinned pages. Original commands, stdout/stderr, request bodies/responses and timing evidence remain available beyond short previews, with credentials re-redacted and provider reasoning omitted. Nonzero command exits are distinguished from runner/validation errors; distinct job/call IDs are not hidden as repeated incidents. Ctrl-C/SIGTERM and ordinary scrollback remain intact.
- **Live SSH and HTTPS acceptance succeeded** against the owner-approved `theredroom@council.zombiedawn.net:22`, using the previously verified ED25519 host pin and encrypted publishing identity. The remote `/home/theredroom/council/index.html` matches the domain's existing HTTPS response and remained unchanged (SHA-256 `d04b6e070fc6aa854a2ecbb6d5979a2630522f1665866b1eb02641998667e261`). No personal SSH configuration or agent was used.
- Created the clearly identified **operator acceptance site** at <https://council.zombiedawn.net/hortator/publishing-check-20260908/> through the document registry with the owner's verified local test context. Seven separately stored assets were delivered at revision7, followed by an exact HTML edit at revision8. Both actual deployments have local Git commits and remote Git receipts; the old release remains retained. All seven HTTPS files matched their local SHA-256 values. A real browser loaded CSS, classic JavaScript, an imported JavaScript module, fetched JSON and SVG with zero console errors. `/hortator/` returned404; namespace control files and `.git/config` returned403; private remote history was not HTTP-accessible. This is an operator-driven tool/transport check, not a model-generated document or a paid provider/Discord conversation test.
- Installed one managed remote audit cron entry, every15 minutes, preserving unrelated entries. A live audit checked the site with zero drift; a second unchanged audit created no repetitive snapshot. Remote metadata/history permissions are0700, remote Git `fsck` passed, and the separate local history repository passed `fsck` with both deployment snapshots. Private remote state is `/home/theredroom/council-publishing`; only static releases are selected beneath the public root.
- Compared live configuration with the stopped-runtime pre-deployment backup. Only global `plugins/document_site` changed to enable automatic saves and the approved SSH destination; every bot/provider/model/grant setting and all **15 decrypted credential entries** remained unchanged. Hortator remained enabled; the four council bots remained paused for the user's activation. No credential values were displayed.
- Created and verified stopped-runtime snapshots before and after setup. The completed backup is `/home/codexy/.local/share/hortator-backups/20260908T054325Z-remote-publishing-ready`: SQLite integrity passed, all15 encrypted entries decrypted with its matching key, and all101 archived file hashes matched. It includes site blobs, queue records, the separate local Git history and every existing runtime store. `.latest-requested` points to this archive; its `RESTORE.md` explains local/remote recovery and remote-ahead safeguards.

The dashboard/server final identity is checked after the final feature commit, rebuild and shared-Screen restart; its deployment receipt belongs under external `logs/publishing-deployment.json` so a later commit cannot turn a copied current-state claim into a stale instruction.

## Combined SSH and agentic-tools merge review (2026-09-08)

Reviewed the user-resolved squash merge `a56febe` against its agentic-tools parent `937c8b8` and the earlier SSH implementation `c45dcbf`. Both sets of standing instructions and implementation files were retained. The backup CLI's directory list contains SSH public exports/host pins together with workspaces, jobs and fetched documents.

The merge duplicated the backup/restore section with incomplete, conflicting directory lists and different consistency instructions. Consolidated it into one procedure covering all seven stores and requiring a stopped runtime for a complete file/database snapshot. Completed the storage inventory and plugin catalog, clarified the distinction between read-only administrative inspection and granted file/document tools, and marked earlier verification/deployment wording as historical. This documentation review does not establish remote delivery or live council acceptance.

## Portable publishing SSH identity (2026-09-08)

Implemented on `feat/document_generation_and_sync`, based on squash-merged `0474890`. The separate agentic-tools worktree was left untouched.

- **42 focused backend tests passed** across SSH identity, operations/backup and security. Coverage includes Ed25519 signing/public verification, OpenSSH fingerprint agreement, ciphertext persistence, public-only command output, repeat-safe creation, invalid/missing identities, wrong master keys, runtime locking, refusal to initialize a missing installation, private-key redaction/config rejection, and public identity recovery from a backup. An initial test invocation referenced nonexistent `tests/test_models.py` and collected nothing; the corrected invocation passed. Ruff and whitespace checks passed.
- Stopped the verified idle foreground server in attached `387556.hortator`, preserving the shared shell and user attachment. Saved before/after archives under `/home/codexy/.local/share/hortator-backups/20260908T025828Z-before-publishing-ssh` and `20260908T025828Z-publishing-ssh-ready`. Both passed SQLite integrity, matching-key decryption, file hashes and owner-only permissions; the final archive contains **15 encrypted entries** and **18 hashed files**.
- The sole credential addition was `ssh/publishing/private_key`, encrypted in the existing vault. Every existing encrypted credential and every configuration body/revision matched the stopped pre-change snapshot exactly. Hortator was the only enabled bot at this check. The public export is `$HORTATOR_DATA_DIR/ssh/publishing.pub`; the restored private key successfully signed a challenge verified with the exported public key. No plaintext SSH private file was produced.
- This stage added `ssh/` public exports and future host pins to the CLI backup. The private identity itself travels in the database with its matching master key. No remote endpoint, host trust, transport worker, automatic upload or remote model command capability was enabled or tested during identity creation.

Final rollout follows the local commit and dashboard rebuild in the same Screen window. Sanitized evidence belongs in external `logs/publishing-ssh-verification.json`, including matching clean startup/build identities and preserved configuration/credential values. No paid completion probes or manual Discord messages are part of this check.

## Private workspaces, isolated Bash and complete reading (2026-09-08)

Implemented in the owner-authorized linked worktree `/home/codexy/codex/astra-council_cabinet-agentic-tools`, branch `feat/hortator_agentic_tools`, from fetched main `04748904e64a7a6202c99ccbf1ff24199782063e` (squashed PR #9). The canonical checkout, its HTML/site work, production data/configuration, port 8000 and shared Screen runtime were not changed by this task. Tests used private temporary data, this worktree's dependencies/build output and browser port **18110**. No push, merge, production deployment, provider-credit probe or live Discord post was performed.

- `HORTATOR_TEST_PORT=18110 ./scripts/check.sh` passed: **385 backend tests in 60.40 seconds**, Ruff lint/format, Prettier, strict TypeScript/Vite production build and **17 Playwright tests in 34.2 seconds** (15 Chromium flows and two build-metadata cases). The backend run had no skips; the three warnings concern existing `audioop`, HTTPX/TestClient and AnyIO deprecations. Dependencies were installed with frozen `uv` and `npm ci` in the isolated worktree.
- After correcting job-retention wording/output-byte display and extending the synthetic inspection fixture, `uv run ruff check hortator tests scripts`, `uv run ruff format --check --quiet hortator tests scripts` and `uv run pytest -q tests/test_agentic_api.py` passed (**2 tests in 1.26 seconds**). `npm run format:check --prefix web`, `npm run build --prefix web` and `HORTATOR_TEST_PORT=18110 npm test --prefix web` passed again (**17 tests in 34.7 seconds**). No backend application source changed after the full 385-test run. Whitespace and local documentation links were checked separately.
- The local runner uses actual **Bubblewrap 0.12.0**, unprivileged Linux namespaces, pidfds, libseccomp, Bash and Python/Pillow. Its **20 focused runner tests** are included in the full run. Real execution covers pipelines/scripts, saved working directories, nonzero exits with valid copyback, simultaneous stdout/stderr byte paging, output/time limits, immediate startup cancellation, shutdown lease release, detached descendants and interrupted restart recovery. Independent controller processes are actually SIGKILLed during setup/running work; namespace init exits rather than leaving background jobs. Real pidfd regressions check acquisition before parent validation and descriptor cleanup on rejected/disappeared processes.
- Sentinel files and synthetic private environment variables remain inaccessible, as do another bot/channel's workspace and a temporary loopback listener standing in for the local admin API. Path/symlink/hardlink/special-file escapes, unsafe output snapshots, process/address-space/tmpfs limits and quota/retention admission are exercised. The host has a read-only cgroup filesystem: memory limits are hard **per-process address space**, tmpfs byte limits are hard, and file count is monitored with strict final validation. This is not evidence of an aggregate cgroup resident/kernel-memory ceiling; [SHELL_RUNNER.md](SHELL_RUNNER.md) records the exact scope.
- A synthetic valid **3,072 × 1,024 PNG, 9,441,284 bytes**, is imported from an already-observed attachment using cached original pixels. A real isolated Pillow command reports its measured dimensions/size and creates a separate **18,718-byte JPEG** with the same dimensions. Current-turn artifact export reaches the existing mocked Discord transport/outbox, and the original SHA-256 remains unchanged. Another real test revokes the shell grant during a running command and verifies cancellation/namespace cleanup in under five seconds, no committed output and no delivery. This does not establish live Discord upload or provider vision acceptance.
- A **914,630-byte HTML fixture** produces **834,603 Unicode characters** and a marker well beyond character 18,000. Stable pagination/search tests and a simulated small-context provider loop traverse the complete snapshot without a second fetch, gaps or lost Unicode; EOF is exact. Old active tool bodies/pairs become explicit references while original requests/results stay immutable. Unique evidence IDs survive reused provider call IDs, preserve final task-budget metadata and require transitive source grants on rereads. No summarization helper/model is called.
- Global/per-bot grants, immutable-owner enforcement, revoked/stale contexts, complete empty-call and all-error feedback, effective configuration validation and bot/channel/turn ownership are covered. Switching document/workspace/web task starts in both orders leaves one finite extension and the existing final-response opportunity. Existing document-task, provider-budget, delivery uncertainty, vision, pricing and site sandbox regressions remain passing.
- Authenticated inspection tests cover bounded file/document paging, binary image metadata, wrong-channel/path rejection and lowered chunk settings. Backup/restore preserves workspace files, fetched snapshots, job logs and tool evidence, with private permissions; unfinished job metadata restores as interrupted without replay. Browser flows save keyless working limits/grants/budgets, inspect private files/fetched text and both job output streams, and verify non-shrinking capability controls/no horizontal overflow at 390 px. Job records in the browser fixture are explicitly synthetic. The mobile screenshot was visually inspected and remains ignored under `web/test-results/`.

The durable feature/setup contract is [AGENTIC_TOOLS.md](AGENTIC_TOOLS.md), with explicit shared-file integration points for the concurrent document branch. At this isolated-worktree check, the final dashboard build was to follow the feature commit and was not a production deployment. Integration and a real end-to-end council workflow were separate owner acceptance steps.

## 20 MiB image intake and checkbox correction (2026-09-08)

Follow-up on `feat/image_cache_webgeneration`, based on `8de7024`, before the user lands the same PR:

- **51 focused backend tests passed** (vision and runtime). New cases exercise the reported 10,583,216-byte size, exactly 20 MiB, rejection above 20 MiB at metadata/header/stream/decoder gates, 40 MiB combined wire budgeting, and one-time retry/persistence of legacy 8 MiB rejections including expired URLs. Synthetic valid PNG files test byte boundaries independently of pixel dimensions; this is not a live provider vision probe.
- The existing document-settings Playwright flow passed. A read-only browser inspection of the live dashboard confirmed every capability checkbox remains 18×18 pixels at 1440px, 622px and 390px widths with no modal horizontal overflow. Screenshots were visually inspected; no bot settings were saved and the diagnostic session was logged out. An initial inspection attempt used the collapsed mobile navigation; opening the bot editor at desktop width before resizing corrected the inspection procedure.
- Ruff lint/format, TypeScript/Vite build, Prettier and whitespace checks passed. Native checkboxes now have a non-shrinking size and keyboard focus outline; long descriptions and disabled-plugin badges retain their space. No permanent UI test was added for this small CSS correction.
- Stopped the idle foreground runtime in attached `387556.hortator`. Backup `/home/codexy/.local/share/hortator-backups/20260908T015448Z-before-image-20mib-checkbox` passed SQLite integrity, matching-key decryption of **14 encrypted records**, **15 file hashes**, owner-only permissions and exact entity/encrypted-entry equality with stopped live data. Images and site blobs are included when present.

Deploy after the final task commit/build in the same Screen window. Record sanitized local rollout evidence in external `logs/image20-checkbox-verification.json`, confirming matching clean server/dashboard stamps and unchanged configuration/credential values. No paid provider probe, manual Discord post, shell tool, remote sync or text-fetch limit change is part of this patch.

## Images, cache pricing and document sites (2026-09-08)

Implemented on the user-prepared `feat/image_cache_webgeneration`, based on the squash-merged footer baseline `9a66b54`. Work was split among vision, pricing and publishing agents, then integrated with shared tool feedback and runtime budget tests.

- The full browser suite passed **15 tests**: 13 Chromium flows and two build-metadata cases. New flows cover saved cache rates, keyless document settings, per-bot document budget persistence, authenticated draft downloads, and real published HTML/CSS/classic/module JavaScript/SVG/JSON. Sandbox checks demonstrate an opaque origin, severed opener, denied cookies/storage, denied dashboard API/other-site/external fetches, and an unaffected dashboard session.
- **285 backend tests passed** in the final suite; Ruff lint/format, Prettier, TypeScript/Vite build and whitespace checks passed. Backend tests cover image bytes in generation/compaction, cache expiry/corruption and bounds, reported versus estimated cache cost with immutable request-time rates, private bot/site scopes, immutable publication and durable queue behavior, complete schema/semantic tool feedback, safe empty usage calls, non-renewable extended budgets and deadline-safe Discord delivery. Transports and provider/Discord identities are synthetic; these checks do not claim a live vision answer or remote delivery.
- Before rollout, stopped the idle foreground Hortator process in attached `387556.hortator`, retaining the existing shell and user attachment. Created `/home/codexy/.local/share/hortator-backups/20260908T011923Z-before-image-cache-sites`: SQLite integrity passed, **14 encrypted entries** decrypted with the matching key, **12 file hashes** and owner-only permissions passed. Entity bodies/revisions and encrypted entries exactly matched the stopped live database. This is a dated observation; inspect `.latest-requested` for the current snapshot.
- The backup CLI now includes `images/` and `sites/` with artifacts and the database/key; restore testing verifies file content and permissions. The pre-rollout archive records an uncommitted implementation explicitly rather than pretending its base commit identifies the new source.
- Owner pricing decision: retain active vision profile input **$0.22/M** and output **$0.66/M**; add cache hit **$0.014/M**, using the existing **$0.22/M** input rate for cache misses. No full peak tariff, hourly switching, other profile repricing, plugin grants or bot activation changes are authorized by this rollout. Existing Hortator-only activation is preserved; the document plugin is available as opt-in.

The final build follows the task commit. Sanitized deployment evidence belongs in external `logs/image-cache-sites-verification.json`: clean matching server/dashboard stamps, one loopback process, authenticated document routes, exact authorized pricing delta, preserved existing configuration/credentials and revoked diagnostic session. No manual Discord posts, paid model probes or remote uploads are part of deployment verification.

## Per-bot diagnostic footers (2026-09-08)

On the user-prepared `feat/debug_footer`, based on main `a350990` (squashed logging PR #7, tree equal to the prior local `1fbaae8`):

- **142 backend tests passed**, including **26 footer cases**. Coverage includes legacy defaults without writes, explicit disable persistence, literal templates/aliases, honest missing measurements, redaction before escaping, UTF-16 bounds, owner-only commands, per-bot settings isolation, all five identities, streaming content and terminal tool-call delivery after an earlier tool round, final-request attribution, separate canonical answer/attachment content, nonce/history reconciliation, embed updates/actual edits, silence, command pagination and incident notices. Providers and Discord transports are synthetic; no model credits were spent.
- **12 Playwright tests passed**: ten Chromium dashboard flows plus two Node build-metadata cases. The new footer flow verifies Hortator-on/Ada-off defaults, saves/reopens per-bot templates, preserves model/persona/activation/tool settings, matches the raw JSON editor, rejects invalid placeholders and checks a 390px mobile layout. After improving button contrast, the affected browser flow was rerun successfully and its screenshot inspected. Generated images remain ignored under `web/test-results/`.
- Ruff lint/format, Prettier, strict TypeScript, Vite build and `git diff --check` passed. The final production build must follow the final commit for matching server/dashboard source stamps.
- Before rollout, the external configuration fingerprint remained unchanged throughout edits/tests. Three recent completed real Hortator generation requests already had TTFT and output-token measurements; this is read-only historical evidence, not a new footer delivery test. No live provider/model/credential/activation setting or SQLite schema was changed.
- Stopped the idle foreground server in attached `387556.hortator`, preserving its shell, terminal configuration and user attachment. Created `/home/codexy/.local/share/hortator-backups/20260908T001457Z-before-debug-footer`: SQLite integrity, **11 file hashes**, owner-only permissions and matching-key decryption of **14 encrypted records** passed. All entity bodies/revisions and encrypted entries matched the stopped live database. This was the rollback snapshot for that rollout; inspect `.latest-requested` for the current one.

After the committed build and Screen restart, write sanitized local rollout evidence to `/home/codexy/.local/share/hortator/logs/footer-verification.json`: one loopback API process, matching clean server/dashboard commit stamps, unchanged configuration fingerprint, effective per-bot footer defaults/readiness, session revocation and preserved Screen attachment. These checks establish local deployment; visual Discord subtext and full council activation remain for operator acceptance. No manual Discord posts or paid probes are part of this verification.

On the same day, the user requested removal of the rolling session and continuation documents. They were deleted, references were updated, and standing rules now require actual Git/Screen/API/backup inspection. Durable documentation lives in AGENTS, README, PLAN, OPERATIONS and this dated evidence ledger.

## Operational console logging

On `feat/improving_logging`, already prepared by the user from main `d33cf80` (version PR #6), on 2026-09-07:

- The initial tree was clean; main, origin/main and the new feature branch matched. Main's tree exactly matched the previous version feature tip `5870b74`. The agent continued this prepared branch without another checkout, branch deletion or push. The existing server was still in the attached `387556.hortator` Screen session.
- **116 backend tests passed**, including **13 console tests**. Coverage includes real persisted-event forwarding, ISO offset timestamps and bot/provider/sequence attribution, healthy HTTP polling suppression, scope/verbosity/replay behavior, folded JSON/tracebacks, secret/query-string/reasoning redaction, terminal-control escaping, bounded history with separate retained errors, pre-startup ledger replay, read-only runtime inspection, repeat summaries without ledger loss, color/plain output, a broken output sink and rejection of wire-debug child loggers.
- Two console tests run the actual CLI on a real pseudo-terminal with isolated disabled drafts and a random loopback port. They send single-key input, observe HTTP visibility/detail/scope changes, send an actual Ctrl-C byte or SIGTERM, and verify orderly exit plus exact restoration of terminal attributes. The existing two real CLI shutdown/SSE tests also pass. No live Discord/provider calls or production configuration mutations are part of these tests.
- Ruff lint and formatting checks and `git diff --check` passed. Dashboard source/dependencies are unchanged, so browser tests were not repeated for this console feature. The deployment procedure still rebuilds Vite after the final commit to refresh its source stamp, then restarts the foreground server in the existing Screen session. Verify authenticated `/api/version` and `/build-info.json` match the committed source, exercise harmless console keys, and confirm INFO no longer prints successful HTTP polls. This procedure does not establish paid provider or full council acceptance.

No bot/provider/profile settings, plugin grants, credentials, Discord notification policy or database schema are changed. The Screen session, shell configuration and external data location are preserved. Existing snapshots are older rollback points; they are not represented as fresh backups of later user configuration changes.

The first live console rollout (`b9c096e`) passed authenticated API/health/polling checks and matching clean server/dashboard build stamps. With no active turns, requests or pending deliveries, the old server stopped through Screen and the new one started in the same attached session. Configuration bodies/revisions had identical hashes before and after. The log confirmed colors, active keyboard controls and no formatting errors. Harmless live `i`, `+`, `f`, `e`, `d` and `0` keys passed; successful HTTP polls stayed hidden at INFO, appeared at DEBUG, and omitted query strings. Defaults were restored. A subsequent formatting refinement renders expanded tracebacks/multiline errors as separate escaped terminal lines; its regression assertion uses a synthetic exception, not a fabricated live provider failure.

The same-day color refinement passed all 13 existing console tests, Ruff lint/format and diff checks. Manual rendering checks confirmed that scope/help/state/snapshot styling adds ANSI colors while preserving the original plain text and escaping untrusted terminal controls. This presentation change does not introduce new runtime behavior or require repeating unrelated browser/provider acceptance.

The first palette rollout exposed inherited `NO_COLOR` in the actual server environment; live help/status lines contained no ANSI codes even though the source/build stamps matched. An explicit `serve --color` override was added for the user's shared Screen command, preserving the shell environment and automatic/plain behavior elsewhere. Console regression tests were rerun after this correction. Live color acceptance must check the actual semantic spans in new help/status output, rather than treating ANSI from an earlier Bash prompt as proof of application colors.

## Running version and Discord formatting

On `feat/runtime_version`, based on fast-forwarded main `c42f0c3` on 2026-09-07:

- Verified [PR #5](https://github.com/donpimponnousacondom-afk/astra-council_cabinet/pull/5) was squash-merged into main at 19:52:07 UTC and that its tree matched local `90671eb`. Let the active Hortator turn finish, stopped the existing server with one Ctrl-C in attached Screen, switched to main, ran `git pull --ff-only origin main`, and created the new feature branch. No merge commit, local main implementation commit, history rewrite, push or additional branch deletion occurred.
- **103 backend tests passed** on Python 3.12. The 23 new cases cover real temporary Git commits/dirty and detached states, ignored runtime files, rejection of unrelated enclosing repositories, an authenticated API whose reported version stays unchanged after a later checkout, read-only owner inspection, explicit/missing/malformed Git-free build stamps, both deterministic command aliases, secret redaction, complete fenced help, owner/bot/webhook rejection, Unicode/fence message limits, native Markdown delivery for all five identities and complete long-output attachments with a closed preview fence. Tests use isolated state and synthetic transports; no live command was posted.
- **11 Playwright tests passed:** nine Chromium dashboard flows plus two Node build-metadata checks. New browser cases compare the banner with the real temporary API and generated dashboard manifest, verify ISO timestamps/full commit/title details, display differing/uncommitted builds, and keep the panel usable without metadata. Desktop/mobile screenshots were visually inspected. Node checks cover Git-free stamps and malformed metadata without echoing inputs. Images/traces remain ignored under `web/test-results/`.
- Ruff lint/format, Prettier, strict TypeScript and Vite build passed. Source stamping is generated during the build and excluded from Git. Container source-stamp wiring was added and Git-free metadata behavior was tested without Docker; an actual Docker image build/run remains unverified under the existing host limitation.
- Deployment must use the final committed source, followed by a fresh dashboard build and a foreground restart in the same Screen. `!version`/`/api/version` and the dashboard identify the actual server/build snapshots directly, so no static PID or inferred live HEAD is a substitute. Local health/assets/auth checks do not establish visual Discord rendering or paid provider acceptance. Full council activation and the new commands' live rendering remain for the user.

The work changes no saved provider/profile configuration, activation flags, credentials or schema. The external data directory and snapshot discovery procedure are documented in [OPERATIONS.md](OPERATIONS.md#backup-and-restore).

## Council refinements and merged PR verification

On `feat/council_refinements`, created from the checked-out main `2a20ca0` on 2026-09-07:

- [PR #4](https://github.com/donpimponnousacondom-afk/astra-council_cabinet/pull/4) was already merged into main at 12:28:47 UTC. The original local typing tip `e8c75d9` and main `2a20ca0` have identical trees; the PR's changed files contain the expected typing implementation/tests/docs and no new runtime or credential files. GitHub reported no CI checks or reviews. The obsolete local typing branch was deleted at the user's request after that comparison. Main and remote refs were left unchanged, with no push.
- **80 backend tests passed** on Python 3.12. Nine new cases cover brief reconnects in the same/separate notification polls, sustained outage/recovery despite startup throttling, reason updates preserving the original duration, unrelated incident reporting and secret redaction, disabled notifications/offline cleanup, intentional client close, public model discovery without authentication/health claims, and actual CLI shutdown under SIGINT and SIGTERM with an authenticated SSE connection held open. The shutdown cases use isolated child processes and verify persisted runtime cleanup and no forced-drain traceback.
- **7 Chromium browser tests passed** against a real isolated temporary API and production build on port 18000. New reasoning cases cover native effort/toggle/budget edits, removal versus false, sibling/vendor JSON preservation, profile persistence/reopening, nested/custom summaries, compaction's top-level replacement preview, invalid-JSON protection, custom structure protection, custom negative budgets and mobile layout. Numeric controls impose no universal vendor minimum. React preview assertions wait for the rendered update. The test profile data and credentials are synthetic; no live dashboard configuration was changed by these tests.
- Ruff lint/format, Prettier, strict TypeScript checking and Vite production build passed. The mobile reasoning screenshot was visually inspected; generated screenshots/traces remain ignored under `web/test-results/`.
- Deployed through the existing attached Screen `387556.hortator`, window `dashboard`. The old loaded server needed its known second Ctrl-C to finish SSE drain, after verifying no active turns/requests or pending deliveries. The tested server is now PID `422205` on loopback port 8000; rediscover before later control. Health, dashboard HTML and matching new JS/CSS assets returned HTTP 200. Authenticated status lists all five configured bots with empty local readiness lists, Hortator online/enabled and the four normal bots disabled. Login/logout revocation passed, the diagnostic session was revoked, and cwd/database/lock/log paths remain in the intended repository/external storage. Screen attachment was preserved.
- `20260907T124253Z-before-refinements` is a complete stopped-runtime rollback snapshot of the user-confirmed configuration. SQLite integrity, nine file hashes, owner-only permissions and decryption of all 13 encrypted entries passed. After deployment, all live configuration bodies/revisions and decrypted credential values still matched this snapshot exactly. No schema change, credential edit or saved model/provider setting change was required.
- **Operator acceptance:** the user confirmed live Discord typing and Hortator's new provider/Kimi K3, and considers context/concurrency configuration resolved. Qwen is set to two concurrent requests for four units. Earlier audit corrections below are historical and superseded; do not repeat them as current blockers. Full normal-council activation/tool/delivery acceptance remains for the user. This feature session made no paid probes, sent no manual Discord messages and enabled no normal bots.

## Earlier migration and recovery

During the standalone-repository migration on the same date, dependencies were restored and the production build, 57 backend tests on Python 3.12 and all 5 browser tests were rerun successfully from `/home/codexy/codex/astra-council_cabinet` inside the shared Screen session. Ruff, Prettier, documentation links and the migrated production API/assets/login/logout checks also passed. Python 3.14 results below refer to the earlier implementation check. The local pre-push guard was checked against feature-branch updates, pushes to main and deletion of main without contacting a remote. Standing repository/runtime rules are in [AGENTS.md](../AGENTS.md) and [OPERATIONS.md](OPERATIONS.md).

Later on 2026-09-07, the missing Screen session was recreated as `343348.hortator` and runtime storage was moved outside Git to `/home/codexy/.local/share/hortator`. A launcher and environment file installed outside the checkout select that directory on all branches. The old database/key were absent before recovery, so that recovery created a fresh disabled-draft setup, not a restoration of prior configuration. The frozen Python dependency sync, locked Node installation, strict TypeScript check, and production build passed. Launcher/environment shell syntax checks passed. The running API's file descriptors point to the external database and lock; Screen's log also points outside the checkout. Data directories are mode 0700 and the database/key/password/log files are mode 0600. Health, dashboard HTML, and matching JavaScript/CSS assets returned HTTP 200. Login and logout passed, the authenticated bot list showed three disabled bots with no tokens, and a post-logout status request returned HTTP 401. The backend/browser suites were not rerun for this host configuration and documentation change; their results below remain the earlier migration evidence. Live Discord/provider integration was unverified at that recovery.

## Earlier typing feature and configuration audit

On `feat/add_typing_indicator`, based on `dev/initial_phase` at `737c6bf`. These observations precede the operator's later configuration fixes and live typing confirmation above:

- `uv run pytest -q`: **71 passed** on Python 3.12, including **14 new typing tests**. The new cases cover Ada, Socrates, Dirac, Curie and Hortator; activity before context preparation and during generation/delivery; silence, provider failure, cancellation and compaction failure; independent simultaneous identities; renewal and scope removal; redacted/throttled nonfatal failures; slow presence requests and paused bots. These are controlled transports, not visual Discord acceptance.
- `uv run ruff check hortator tests` and `uv run ruff format --check hortator tests`: passed. No UI source changed; the existing production build was retained, and frontend/browser checks were not repeated for this backend-only feature.
- Recreated the absent Screen using the user's `.screenrc` and `bash --login -i`. Verified interactive/login Bash, configured PS1 and `ll` alias. The existing configuration supplies 50,000 lines of scrollback and the xterm alternate-screen override. Host startup files were not edited. Mouse-wheel behavior in the user's terminal still requires their observation.
- Restarted the server with the tested code in attached `387556.hortator`, window `dashboard`. Health and dashboard returned HTTP 200; authenticated readiness had no missing-field issues for all five bots, Hortator reconnected online, logout revoked the diagnostic session (subsequent status HTTP 401). API cwd resolves to this repository and database/lock/log paths resolve outside Git. One API process listens on loopback port 8000.
- The stopped-runtime archives `20260907T113338Z-configured-before-typing` and `20260907T115803Z-configured-before-deploy` passed SQLite integrity, SHA-256 file checks, and decryption of all 12 encrypted entries using their matching keys. They include configuration, history, credentials, artifacts and host launch settings with owner-only permissions. Live snapshots at 14:06 and **14:17 Europe/Madrid** capture the user's timeout and new Ollama settings; the latest is `20260907T121700Z-configured-final`, including the disabled Ollama provider. Both passed the same checks for all **13** encrypted entries. Validation used immutable SQLite reads and verified all nine file hashes with WAL/SHM excluded. Logs/artifacts were copied separately rather than atomically with SQLite.
- All five live Discord tokens matched their distinct configured applications and stored user IDs; Message Content Intent, guild membership and all seven effective channel permissions passed, without Administrator. Featherless model discovery and plan lookup returned HTTP 200. The original selected models are available and advertise tools. The user's new Ollama endpoint returned a public model catalog with `kimi-k3`, while the saved profile uses `kimi-k3:cloud`. Its credential field contains the endpoint URL and needs a real cloud API key; the public catalog response does not establish authentication. These issues and Featherless's Qwen concurrency limit prevent claiming the entire setup is ready for simultaneous activation; see [CONFIGURATION_STATUS.md](CONFIGURATION_STATUS.md).
- Historical live ledger evidence includes successful Hortator Kimi requests/deliveries through Featherless, three brief Hortator reconnect pairs, one 120-second provider timeout and a cancelled Dirac request. No normal bots were enabled by the agent, no Discord messages or typing pulses were manually sent, and no paid completion probes were made. The new Ollama profile, normal-bot end-to-end tool/delivery behavior and visual typing remain for operator acceptance.

## Earlier baseline checks

| Check | Result |
| --- | --- |
| Backend suite, Python 3.12 | 57 passed |
| Backend suite, Python 3.14 | 57 passed |
| Ruff lint and formatting | Passed |
| TypeScript strict checking and Vite production build | Passed |
| Prettier frontend formatting | Passed |
| Chromium browser suite against a real temporary API and production UI | 5 passed |
| Local production startup, static assets, authenticated API and session revocation | Passed on port 8000; three disabled drafts, no external credentials |
| Compose YAML parsing and deployment settings | Passed |
| Docker image build / container startup | Unverified: Docker daemon socket access is denied in this environment |
| Live Discord gateways, OAuth invitations, OpenRouter/model and media endpoints | Unverified: operator credentials and Discord channel IDs are required |

The Python tests cover these behaviors:

- Exact owner identity, impersonation/webhooks, unauthorized model tools, command routing without model calls, protected credentials, encrypted storage, secret redaction, token/application mismatch, preservation of public application IDs and invite links, session cookies, CSRF and origin checks.
- Fragmented streaming responses and tool arguments, raw provider parameters, missing usage, hidden reasoning exclusion, provider metadata and partial output on failure, model-specific versus provider-wide errors, isolated credential overrides, circuit recovery and per-request cost thresholds.
- Independent timer decisions, deliberate silence, duplicate input, arrivals during generation, cancellation, cooldowns, ambiguous delivery, restart recovery, scoped memory, model swaps, tool-round budgets, compaction boundaries and failure rollback. Current guild/channel/thread configuration is checked again before scheduling and sending; retired IDs cannot inherit another bot's historical memory.
- Plugin permission enforcement, public-network fetch boundaries and DNS rebinding checks, Brave search key selection, image/audio attachment ownership, and read-only Hortator inspection.
- Exclusion of a second process from the same runtime directory, and a live SQLite backup restored with matching credentials, memory, event history and artifacts. Existing backups cannot be overwritten.

The browser suite covers login, pause/resume, command help, provider creation and write-only key entry, incomplete-setup errors, profile cloning, advanced parameter JSON, personality-preserving model swaps, all operational pages, and desktop/mobile layouts. Its seeded trajectory is produced by the actual engine using synthetic provider responses: a memory tool call, reply, delivery and compaction. Request bodies, prompt construction, tool results, delivery evidence and JSON export are inspected in the UI. This fixture only runs in an isolated temporary test directory; production begins with disabled drafts and no traffic.

Dependency deprecation warnings remain in the test client (and Python 3.12's Discord audio dependency); they do not fail the checks. The tests establish application behavior with controlled endpoints, not compatibility with every provider's interpretation of the OpenAI protocol or a large-scale production load limit.

## Repeat the checks

From `/home/codexy/codex/astra-council_cabinet`:

```bash
uv sync --frozen
npm ci --prefix web
(cd web && npx playwright install chromium)
./scripts/check.sh
```

Browser failure screenshots/traces and successful overview/trajectory screenshots are written under `web/test-results/` and ignored by Git.

## First live acceptance

After completing the dashboard's setup steps:

1. Authorize distinct Discord applications for Hortator and at least two council members, with Message Content Intent enabled. Set the council and separate reporting channel IDs. Verify each gateway reports online.
2. Choose real provider/model profiles, enter credentials, then activate the bots. Post a topic as The Boss. Inspect each activation's request, output/silence and delivery; confirm independent cooldowns and thread-specific history.
3. Ask Hortator for status and a model-assisted incident summary. Confirm `!status`, `!stop all`, `!start all`, prompt/model changes, and `!dm` operate under the owner's identity. Attempt a command from another human account and verify it is ignored with no configuration change or model call.
4. Force compaction through the Context panel, then inspect the before/after summaries and source boundaries. Swap a bot's model profile and confirm its personality, memory and tool grants remain intact.
5. Exercise a controlled failure with a temporary profile or credential, inspect its attribution and notification, then restore it and verify recovery. The stop control cannot recall a message already accepted by Discord; uncertain acceptance must remain visible in the outbox.
6. Enable the optional search/image/TTS plugins with their own credentials and endpoint options, then verify their provider-specific responses and Discord attachments. Keep their external usage separate from chat-model costs.

These live steps are provided for external acceptance; they have not been represented as completed tests.

## 2026-09-08 — expanded sandbox tools and Python 3.14

The application and real Bubblewrap jobs were verified on the operator's installed **Python 3.14.4**, using an isolated test virtualenv while the shared runtime remained running. The toolchain uses uv 0.12.9 and the SHA-256-verified micromamba 2.9.0-0 bootstrap. pip 26.2.1 is the only added locked dependency; existing dependency versions were preserved while obsolete interpreter wheel entries were removed from the lockfile.

- `UV_PROJECT_ENVIRONMENT=/tmp/hortator-toolset-venv-20260908 HORTATOR_REQUIRE_SANDBOX=1 HORTATOR_TEST_PACKAGE_NETWORK=1 HORTATOR_TEST_PORT=18114 bash scripts/check.sh` passed locked dependency installation, Ruff lint/format, the initial 536-test Python suite, npm locked installation, Prettier, TypeScript/Vite build and **18 Playwright tests** using separate temporary data and port 18114.
- After the final readiness probe, standalone receiver compatibility check and existing-installation catalog correction, the full Python suite was rerun with both sandbox/network flags: **537 passed**, two TestClient dependency deprecation warnings, no skips (140.96 seconds). The final Ruff checks passed. A separate focused shell/publishing run passed **39 tests**, and private inspection/control API checks passed **2 tests**.
- Real subprocess tests cover Python/python3/python3.14 resolving to Python 3.14; synthetic agent identity; process/network inspection; jq and Perl modules; Git initialization/commits; ordinary venv/ensurepip and uv-created environments; actual pip/uv wheel installation; EXTERNALLY-MANAGED refusal on the base interpreter; per-job package disposal with persistent deliverables; package byte/entry exhaustion; and existing ownership, import protection, link rejection, output paging, timeout/cancellation and parent-SIGKILL cleanup.
- Opt-in public-network checks performed certificate-verified curl/wget HTTPS downloads, Git HTTPS remote discovery, installation/import of six 1.17.0, and native zstd 1.5.7 installation plus repeated installation through `pkg`. No ImageMagick application was installed. Node is absent from the supplied sandbox toolchain. These checks use disposable package storage and synthetic workspaces, not live provider requests or Discord sends.
- The existing saved 256 MiB/12-process shell limits were tested separately: uv installed the small Python package, but micromamba aborted with an allocation failure. The tested 2 GiB/16-process defaults completed the Python/native workflow. This evidence motivates the scoped live shell-limit adjustment; new package scratch defaults are 2 GiB/50,000 monitored entries. Existing explicit configuration remains authoritative until deliberately changed.
- `uv build --wheel` succeeded; all five shell assets were present and the pip/pkg wrappers retained executable permissions. The `python:3.14-slim-trixie` Docker manifest was verified. Docker image build/runtime validation was unavailable because the account could not access the Docker daemon socket; the Docker recipe still requires a compatible outer namespace policy.

The application migration does not replace distribution Python or change the separately managed publishing receiver's interpreter contract. Resource documentation distinguishes per-process address space, hard tmpfs byte ceilings, monitored entries and strict workspace export validation. These tests do not establish live Discord/provider generation or remote publication acceptance. Committed rollout uses the shared-Screen refresh workflow; its external `logs/next-feature.json` and startup-captured version provide deployment evidence without a rolling source-tree handover.

### 2026-09-12 — Reasoning configuration in operational logs

Added bounded, credential-redacted native reasoning setting summaries and profile
revisions to turn start and provider request start/completion. Request summaries
use the assembled payload after compaction overrides. Mock provider coverage
checks an override from low to max, folded console visibility, revision identity,
and separation of absent/disabled controls from private reasoning text.

Validation: provider diagnostics plus console tests passed (38 tests); the 18
provider diagnostics tests passed again after ensuring credential masking occurs
before field truncation. Ruff and diff whitespace checks passed. These are mocked
request checks; they do not establish that an upstream model honors its controls.

### 2026-09-12 — Remove hidden fixed image budget from compaction

Live baseline: Ada event #18517 had 93,478 estimated tokens and 12 images;
Dirac's corresponding compaction had 74,797 tokens and 9 images. Their saved
262,000-token/78% profile had a 204,360-token threshold; the fixed eight-image
limit caused these compactions. Calibration did not raise either estimate.

Implemented per-profile request image count and original-byte budgets, exposed
in the modern editor and shared by planning, retained-tail selection, summary
batching and final wire validation. Old profiles default to 8 images/40 MiB.
The owner authorized 256 images/512 MiB for the two affected DeepSeek profiles;
other configuration remains intact. Compaction events identify all triggers,
measured counts, limits, channel and profile revision. No history is discarded.

Validation: 110 focused vision/context-responsiveness/provider-streaming/console
tests passed; all 37 vision tests passed after the final added budget/default
coverage. The isolated modern browser test passed, saving 256/512 through the
editor and confirming they survive another profile edit alongside native JSON.
TypeScript/Vite build, Ruff and diff checks passed. Tests use synthetic images
and mock providers; they do not claim live acceptance of 256 images by DeepSeek.
Deployment/configuration backup receipts belong outside source Git under the
runtime logs and external backup directories.
All 15 compaction-limit tests also passed, preserving complete-summary and
retained-text-cap behavior independently of the new image budgets.

### 2026-09-12 — Finish SSE limit separation and remove temporary patch note

Confirmed saved image budgets on both DeepSeek profiles: 256 images/512 MiB;
Hortator remains max reasoning, 512,000-token window, 87% threshold; council
profile remains low reasoning, 262,000-token window, 78% threshold. Both retain
32,768-token summary caps. Curie remains disabled. At the initial read-only check,
no compaction/provider failures had been recorded since startup event #18767.

Removed the pasted temporary comment only after completing its separate SSE
recommendation. A regression streams 26,000 metadata-heavy chunks totaling more
than 8,000,000 response bytes, with just 78,006 bytes of reasoning plus final text;
it completes even with a 100,000-byte synthetic buffered-body/output allowance.
Additional tests cover split unterminated lines, multiline events, comments,
UTF-8 accounting, private partial reasoning, tool/detail payload limits, current
metadata bounds and buffered JSON failures with actual observed/allowed bytes.
Local bounds do not trip provider health. Genuine protocol validation and existing
compaction retention requirements are preserved.

Validation: streaming/diagnostics/compaction suite passed (90 tests), then final
streaming/provider/console suite passed (91 tests) after adding metadata/tool
boundary coverage. Ruff and diff checks passed. These are mock/synthetic tests,
not paid model or Discord validation. Runtime rollout uses the shared Screen
refresh command and its external startup/build receipt; no configuration changes
are needed for this parser fix.

### 2026-09-12 — Two-hour task deadlines

Raised document/work task validation maxima and the modern file/reading editor
bound to 7,200 seconds. Defaults and provider per-request timeouts are unchanged.
Both modern and legacy editors already contain a workspace/file-reading task
field; the earlier conversational claim that modern lacked it was incorrect.
It is conditionally shown in Capabilities for granted workspace/shell/web-fetch
capabilities; the frozen legacy frontend is unchanged by this patch.

Validation: 35 document configuration, agentic API/runtime and runtime-feedback
tests passed. Direct model validation accepts 7,200 for both fields and rejects
7,201 at the corresponding field. Ruff and diff checks passed. Existing deadline
semantics are tested with short synthetic timeouts; no two-hour live run claimed.
The owner's requested live change sets only Hortator's two task deadlines to
7,200 via the revision-aware service, recorded in normal config events and an
external deployment receipt.

### 2026-09-12 — HTTP 413 request-size evidence

Event #22861 (`req_6da59775d59144b1a85e`, bot v) has 18 inline images totaling
38,333,287 original bytes / 51,111,068 base64 bytes. Reconstruction from the stored
request gives 51,489,386 JSON bytes (49.1041 MiB), exceeding DeepSeek's documented
48 MiB / 50,331,648-byte limit by 1,157,738 bytes. No private reasoning replay
entries were present. Historical body size is reconstructed, not a captured
Content-Length. Its preceding successful 17-image request reconstructed to
48,028,506 bytes (45.8036 MiB). The 413 response itself contains no numeric limit.
Source verified: https://api-docs.deepseek.com/guides/vision/#limits.

Implemented exact single-serialization request-size capture for future calls,
before transmission, with numeric-only size evidence and documented-limit
provenance. The detached encoder preserves native JSON/UTF-8 and provider headers.
Tests verify HTTPX Content-Length matches recorded body bytes, image/base64 counts,
folded console visibility, private diagnostics and HTTP 413 classification without
provider-health failures. Noncanonical endpoints/proxies retain unknown limits.
151 provider/streaming/diagnostics/vision/console tests passed; Ruff/diff checks
passed. No paid diagnostic request was sent and no vision policy was changed.

### 2026-09-12 — Ten-image profiles and request budgets

All 16 saved model profiles now explicitly use `max_request_images=10`, including
Hortator's separate reasoning profile. The revision-aware owner service applied
this as one offline transaction; normalized profile comparisons confirmed that
only the image count changed, and all non-profile records were preserved.
The two DeepSeek byte budgets remain 512 MiB; other profiles retain 40 MiB.

New profiles and records without an explicit count default to ten. The schema
has no fixed count maximum; direct validation accepted 100,000 while retaining
positive-count validation. Discord create/edit capture now admits ten per
message independently. Existing vision tests cover all ten authorized downloads,
refusal beyond the request count, explicit smaller/larger profile budgets and
bounded compaction batches. Combined provider/streaming/diagnostics/vision/console/
Discord-intake/compaction validation: **186 passed**, with two existing dependency
deprecation warnings. Ruff format/check and diff checks passed. No paid test
request or live ten-attachment Discord test was sent.

A complete stopped-runtime backup was taken before the configuration update at
`/home/codexy/.local/share/hortator-backups/20260912-ten-image-profiles`; SQLite
`quick_check` returned `ok`. Normal config events and the private numeric receipt
`$HORTATOR_DATA_DIR/logs/ten-image-profiles.json` record old/new revisions and
image budgets. Deployment uses the existing shared-Screen refresh workflow;
`logs/next-feature.json` records the resulting startup/build verification.

### 2026-09-12 — Expire handled image inputs instead of repeatedly compacting them

Investigated V's turn `turn_70d1b0e0becd40d583a1` and events #25228–25243.
Compaction was triggered solely by four retained images against a one-image
profile budget, at 109,872 estimated tokens versus a 460,800-token threshold.
The first 23-message batch produced an accepted 19,131-token summary (limit
32,768). The next pending message, `1548172836420718693` (seq 15959), contains two
ready images totaling 2,398,504 bytes; the previous implementation could never
fit that indivisible message into a one-image batch. Its old error's 407,347
figure was the allowed token budget, not observed input size. All batches had to
succeed before a checkpoint commit, so retrying repeated the earlier paid batch.

Implemented current-turn selection using each bot/channel's existing last_seen,
metadata-only old/excess attachments, fixed image inputs through tool rounds,
text-only compaction, and source removal/deletion checks on subsequent requests.
Preserved current-generation pixels when text compaction advances their source
checkpoint. Failed/cancelled turns do not acknowledge input. No operator profile,
image bytes, memories or existing summaries were rewritten by the deployment.
New omission warnings include both count and byte limits plus the binding cause.
Compaction token errors now name actual required and allowed estimates separately.

107 vision/compaction/responsiveness/runtime/feedback/error tests passed, followed
by 185 addressing/concurrency/typing/intake/footer/provider/streaming/diagnostics
tests: 292 distinct tests, with two existing dependency deprecation warnings.
Coverage includes two old images under a one-image profile, text-only forced
compaction, new-image overflow without compaction, independent bot boundaries,
retained pixels through tool rounds followed by expiry, original cache retention,
source deletion and explicit token-budget diagnostics. Ruff/diff checks passed.

An offline replay copied only the relevant current conversation/configuration
into temporary private storage and prohibited provider calls. V's unmodified
shared profile was revision 11 / count 3 (the owner edited it during diagnosis).
The new preparation produced 0 image inputs, 4 historical metadata-only images,
93,920 estimated tokens versus the 460,800-token threshold, and no compaction or
provider call. The live database was not modified by this replay. This validates
input preparation, not the quality of a newly generated model answer.

The deployment procedure uses a stopped-runtime complete backup at
`/home/codexy/.local/share/hortator-backups/20260912-turn-scoped-images`, then the
shared-Screen refresh workflow. Its external `logs/next-feature.json` receipt
records actual startup/dashboard matching; no source branch is pushed.

### 2026-09-12 — Per-bot memory budgets and 5% consolidation headroom

Implemented the final owner preference: `bots.memory_char_limit` is a strict
integer from 1 to 48,000, default 48,000, exposed only in the modern Capabilities
editor. Zero/negative/unlimited sentinels are rejected. Bot/global memory plugin
grants control both tool access and automatic note injection without deleting
notes. Existing records receive defaults without being rewritten.

166 backend tests passed across `test_memory_budget`, `test_plugins`,
`test_tool_feedback`, `test_runtime`, `test_runtime_feedback`,
`test_silence_policy`, `test_security`, `test_context_responsiveness` and
`test_compaction_limits`. The 18 new memory checks cover schema/API bounds,
per-bot persistence, scope, Unicode/NUL character accounting, the 8,000-note
bound, 50,400 default hard ceiling, accepted overshoot warnings, sequential
consolidation, lowered limits in captured contexts, owner/tool parity and
plugin disable/re-enable with retained notes. A mocked three-request model turn
writes 104/100 characters, receives the warning in the next prompt/result,
reduces to 90, then answers successfully. No public provider was called.

The targeted modern `workbench.spec.ts` browser test passed against the isolated
port-18000 fixture with a separate `/tmp/hortator-memory-budget-web` build. It
checks 48,000 default, native 1–48,000 bounds, rejection of zero/negative/blank/
above-maximum input without saving, per-bot 1,200 persistence/reopen and another
bot remaining unchanged. Existing silence/footer controls continue to work.
TypeScript/Vite build, Ruff check/format, targeted Prettier and diff checks pass.
The test suite reports two existing Starlette/TestClient deprecation warnings.
Legacy source was not edited. These are fixture tests, not live-model acceptance.

Read-only inspection found all six current bots omit the new field and retain
their memory grant, so they receive the effective 48,000 default after upgrade.
No live notes, credentials, provider/model settings or source branches were
rewritten for testing. Deployment uses the existing shared-Screen `--refresh`
workflow after the source commit; its external `logs/next-feature.json` receipt
records the actual matching dashboard/server identities. No push is performed.

### 2026-10-06 — Manual Trigger follows recent human conversation

- Reproduced the routing distinction in isolated fixtures: ordinary scheduling
  selects an old pending thread while an untargeted manual Trigger selects the
  root conversation with newer human activity. Verified explicit channel override
  through the control service and persisted turn destinations with a mocked provider.
- `pytest -q tests/test_single_shot.py tests/test_discord_dispatch.py`: **45 passed**
  (28 single-shot tests plus 17 dispatch tests). Covers late backfill,
  external bots/webhooks, deleted/unknown-author messages, activity directed to
  another member without taking its reply/attention claim, disallowed rooms, reset cutoffs, owner-only Hortator activity,
  empty human history and existing one-shot admission/cancellation behavior.
- `ruff check hortator tests`: passed. No live Discord sends, provider requests,
  configuration changes or context resets were used for these checks.
- Full-suite and final-head CI/review evidence is recorded with the PR and in
  ignored `audit/2026-10-06/06-manual-trigger-recency/`; the focused checks above
  alone do not establish full-suite or deployed readiness.

- Independent review caught that authenticated `!dm` questions lacked human-author
  metadata. The trusted command producer now records it and the original Discord
  timestamp without creating a live mention/reply activation; a regression exercises
  the real command handler and checks ordering against a newer conversation.

### 2026-10-06 — Readable channel and thread labels

- Added a nullable cached channel name with an additive migration that preserves
  existing IDs and parent/guild metadata. Message observation, authorized reconnect
  history and known-channel rename events refresh names; polling only reads them.
- `pytest -q tests/test_channel_labels.py tests/test_history_scope.py tests/test_context_reset.py tests/test_engrams.py`:
  **76 passed**, covering old-schema migration, real gateway ingestion, empty-history
  reconnect, empty text/forum thread creation, known-thread rejoin, rename scope, unchanged bot/Engram data and the existing memory/reset contracts.
- Browser fixtures cover readable Engram headings/options, original reset IDs,
  duplicate thread names, parent-room fallback, unknown channels and shared
  clean-slate/context labels. Final browser/CI/review evidence is recorded with the
  PR and under ignored `audit/2026-10-06/07-channel-labels/`; fixtures do not establish
  live Discord acceptance. No bot configuration or memory changes are required.
- Browser conversation-context suite: **4 passed**, including the existing Engram
  configuration/reset tests and the shared label regression. Two initial failures
  were test-fixture mistakes (wrong navigation label and incomplete mocked context
  payload); corrected fixtures passed without changing application behavior.
- Snapshot suite: **18 passed**, with two existing dependency deprecation warnings.
  Ruff, formatting, TypeScript and isolated production Vite build passed. The
  production dashboard files were not overwritten by the test build.

- PR review identified that successful thread creation had discarded already-known
  name/parent metadata. The creation path now saves actual returned names before
  exposing contexts; tests cover both text-channel and forum response shapes.

## 2026-10-06 — per-human directed attention queue

The owner reported a reply attached to a different human's message. Read-only request/event evidence showed the original draft was correctly suppressed, followed by a fresh request with the second human's activation; generated text nevertheless answered the earlier screenshot. The owner requested queuing separate humans instead of cancelling an active directed answer.

The runtime now pins the selected human through preparation, coalesces only that human's input in that channel, schedules the oldest waiting human, and keeps unclaimed humans above the handled-message cursor. Same-human/same-channel updates can still supersede unsent drafts; routine priority and in-flight Discord delivery behavior remain unchanged. No configuration, prompt, schema or grant changes.

Local isolated verification: `pytest -q tests/test_addressing.py tests/test_single_shot.py tests/test_background_jobs.py tests/test_secretary.py tests/test_role_mentions.py` **129 passed**, two existing dependency warnings. Regressions cover arrivals before launch/during preparation/generation/send gap, three-human ordering, per-human coalescing, same-human replacement, restart persistence, and another thread. Ruff check/format passed. A first restart-test fixture forgot to reconnect the simulated gateway after recovery correctly marked it offline; the fixture now models that reconnect. No live provider calls or Discord sends were made for these tests. Full-suite and dual independent PR review evidence will be recorded on the published PR after they settle.

PR86 review follow-up: Sol independently reproduced Engram coverage dropping a queued raw question and ordinary compaction dropping its pixels. The parent confirmed both. Context preparation now restores eligible pending/current-turn human rows even below a prior checkpoint and pins them through automatic compaction; Engram reduction retains unhandled rows. Explicit manual compaction still works, with subsequent queued turns recovering their raw input. Existing reset/deletion/owner filters and hard budgets remain active. Added mocked provider regressions for three-human Engram reduction and queued text/pixels across automatic, existing-checkpoint and manual compaction. Full final-head evidence remains in the PR review digest rather than inferred from earlier-head results.

Luna independently reproduced an existing same-human race during the reasoning viewer’s asynchronous pre-send capture check. Delivery now performs that preparation before its final deadline/queue/configuration checks and before marking the outbox as sending. Two worker-thread-gated regressions distinguish same-human supersession from another human waiting; the already-started Discord-send test continues to protect delivery uncertainty.

## 2026-10-07 — remove speculative Bearer-word redaction

The owner reported that Loki's ordinary “bearer doors” became “bearer [REDACTED]” and explicitly requested removing token-word guessing entirely, without a replacement pattern. An empty-vault reproduction confirmed the shared regex alone caused it. Removed that substitution and its now-unused import; credential isolation, exact known-value replacement (including the existing minimum length/public-identity exception), and structured secret fields are unchanged. Historical stored messages are not rewritten.

Before the fix, final-scope regressions reported 15 failures and two passes. After removal, `pytest -q tests/test_security.py tests/test_global_memory.py tests/test_documents.py tests/test_tool_feedback.py` reported **164 passed**, two existing dependency warnings; Ruff check/format and `git diff --check` passed. Cases cover ordinary prose, variable references, unknown plaintext header examples, known credentials, nested structured secret fields, and mocked answer delivery/outbox/ledger. No live provider calls or Discord messages were sent for testing. Final CI and independent Luna/Sol evidence will be recorded on the PR after completion.

The owner's follow-up inventory found duplicate Bearer heuristics in console rendering and private reasoning pages/downloads; both are removed under the same authorization. The separate console assignment heuristic, structured-field/header masking, reasoning/Engram boundaries and answer-format validation are documented in OPERATIONS and unchanged. Synthetic probes confirm that `secret: garden` is still masked in console text and literal reasoning tags are still removed from public content. No publication-blocking credential scanner was found in the sync worker or receiver.

The expanded focused run, adding `tests/test_console.py` and `tests/test_reasoning_viewer.py`, passed **235 tests**, two existing dependency warnings, in 36.08 s. Initial presentation tests failed before removal; one new page assertion also needed the viewer's existing code-fence wrapper, corrected without changing product formatting. Regression coverage preserves ordinary Bearer prose in console, private pages and full downloads while masking a synthetic known credential, including a credential installed after capture. These are isolated fixtures, not live Discord/provider validation. Evidence is retained in ignored `audit/2026-10-07/01-bearer-prose/`.

### TTS discovery and Mistral JSON speech — 2026-10-08

- Focused verification: `uv run --frozen pytest -q tests/test_tts.py
  tests/test_plugins.py tests/test_tool_feedback.py`: **94 passed**. Covers existing
  binary media, authenticated listing, per-bot credentials/configuration, cursor
  continuation, per-call voice isolation, unsupported providers, grants/help,
  malformed JSON/base64/catalogs, existing size limits, HTTP errors, redirects
  and cancellation. Two initial failures were test setup errors (nonexistent
  Vault.delete and a recursively patched HTTP factory), corrected before this run.
- Whole-repository Ruff lint/format, four verification-runner tests and diff
  whitespace checks passed. Full application-suite evidence belongs to PR CI;
  the focused count is not a full-suite result.
- Live read-only Mistral probes verified `/v2/audio/voices`: `page_size=2` yields
  two records and a `next_page_token`; `page_token` retrieves different records.
  `limit` is not the v2 page-size parameter. Default preset inventory: 30 voices.
- An isolated Kernel exercised the real registry, saved credential, catalog and
  generation with Marie Curious (`fr_marie_curious`). The 21-character test
  returned an 8,761-byte MP3, validated with ffprobe (1.326762 seconds). This
  confirms JSON/base64 conversion through the artifact path; it is not a live
  Discord delivery or a model-choice acceptance test. No live configuration or
  default voice was changed, and no bot key was printed. Provider billing was
  not reported, so no measured price is claimed.
- Private evidence: `audit/2026-10-08/tts-voices/`. Sources and operational limits
  are in [TTS](TTS.md). No database migration or dependency change is involved.

## 2026-10-13 — bounded finish-first path (PR #112)

The owner accepted valid bare `end_cycle {}` followed by exactly one tool-free
request for the first public answer when no draft exists. Existing drafts stay
immutable. This is a supported ordering, not a strike; even strike limit 1 or
an exhausted work-round budget permits that single answer request. Any tool
calls, empty/wrapped text or incomplete output in it stop without another
request. Allowed companion writes/attachments execute once; a failed companion
stops before the answer request. Engram provenance validates the preceding
finish and the actual answer request separately; delivery/footers use the latter.
No bot modes, grants or provider settings were changed.

Local synthetic evidence: the initial reverse-path/core regression run passed
69 tests. The broader run passed 256 tests and failed three stale assertions
expecting prompt v2 rather than the new v3 (ordinary/slash/panel context cases);
those assertions were updated without dropping the context checks. The affected
suites were rerun after that correction (result below). Existing immutable-draft
and once-only write tests remain in place. The response-controls browser test
passed (1 test, 12.0 seconds), and TypeScript/Vite build, frontend formatting,
Ruff and diff checks passed. No live provider or Discord experiment was performed.
The already-open PR requires fresh Luna/Sol reviews and CI for the pushed head;
previous-head checks do not establish readiness for this extension.

Corrected rerun: `test_response_protocol_config`, `test_end_cycle_reverse`,
`test_end_cycle_boundaries` and `test_end_cycle` passed **123 tests in 37.81s**,
with the same two existing Starlette/httpx deprecation warnings. Combined with
the unaffected passes above, all 259 selected regressions have passing evidence;
this is focused evidence, not a local full-suite claim.

Independent Sol review of published head `12f55e9` found a delivery-observability
edge case: confirmed written text followed by cancellation of a native voice
companion kept the outbox receipt but skipped the reverse-order linkage and
reported `text_only`. A focused real `Engine.deliver` probe reproduced this
with sent/unknown outbox rows. Publication provenance now finalizes from the
confirmed text receipt even when a later companion is cancelled; nothing is
resent. The regression is tracked in `test_end_cycle_reverse`. The reverse,
immutable-recovery and voice-note suites passed **55 tests in 18.58s**, with two
existing deprecation warnings. This finding was disclosed to Luna before her
final delta review and is not counted as an independent Luna discovery.

Sol's subsequent fault injection on `bac3e74` found that a failure writing the
new publication-link event could mask a concurrent voice-send cancellation.
The publication boundary now preserves `CancelledError` and chains the diagnostic
exception as its cause. The tracked test covers both normal linkage recording
and rejected diagnostic writes, requiring the confirmed text to remain sent.
The same reverse/recovery/voice suites passed **56 tests in 18.49s** with the two
existing warnings. Luna was informed of this finding; it is also Sol-attributed.

## 2026-10-13 — narration is not an answer draft (field-report §7 item 1)

The published #112 implementation froze text accompanying action calls without
`end_cycle`. A new read/write regression reproduced the reported defect before
the fix: 2 tests failed because delivery sent “Let me check your notes” / “I will
save that” instead of the answer produced after receiving tool results.

Only text-only responses and failed finish batches can now create an immutable
answer draft. Narrated action batches run once, count a strike and remove action
tools; bounded finalization can publish its first answer with `end_cycle` using
the results. Finalization cannot replay the work. If it produces a text-only
answer, that real answer becomes immutable for later confirmation. The existing
bare-finish/one-tool-free-answer order also remains available when no draft
exists. Strike defaults/limits, grants, bot modes, and owner-reserved policies
are unchanged. Mode-aware v4 guidance and dashboard help distinguish these paths.

Local synthetic evidence: 106 focused cycle/narration/recovery/reverse/boundary
tests passed in 36.29s (two existing dependency warnings). This includes final
answer Engram and delivery provenance, strike limits 2/3/5, preventing action
replay, freezing a later real text-only answer, and finish-first ordering after
narration. The response-controls browser check passed (1 test, 12.0s), including
current prompt preview and help text. Ruff, frontend formatting, TypeScript/Vite
build and diff checks passed. No live provider or Discord probe was performed.
Remote CI and the two independent reviews must target the published PR head.

The additional response-configuration, tool-feedback, ordinary-reply and Engram
integration suites passed **163 tests in 38.30s**, with the same two dependency
warnings. Total selected local evidence: **269 passed**; this is focused evidence,
not a local full-suite claim. Logs are in the ignored dated narration audit folder.

Luna's independent review of open PR #113 at `02e0342` found that ordinary
failed/help action receipts during narration still triggered the finish-companion
hard stop. The parent reproduced three cases (invalid arguments, usage-only help,
and a partial-success batch): each stopped before the first final answer. The
classification now applies only to actual `end_cycle` batches. Narration can
report those receipts in its bounded final answer without retrying actions; real
finish-companion failures remain terminal. All three regressions pass in 1.14s.
The finding was disclosed to Sol after both initial reviews and is Luna-attributed.

## 2026-10-13 — operator-owned remote hosting and publishing diagnostics

The receiver no longer creates or validates remote `.htaccess` files, following
the owner's explicit decision after renaming the managed file. Tests verify
fresh namespaces have no generated rules; edited, removed, renamed and symlinked
operator rules permit delivery/status/audit and remain untouched. Existing
namespace ownership and interrupted-registration recovery checks still run.

The earlier isolated SSH reproduction proved that a stderr login banner hid the
receiver's structured refusal on stdout. New transport tests retain that refusal
and exit code, redact known credentials, and check bounded stdout/stderr fallback,
malformed JSON, stderr-only failures and empty diagnostics. The three publishing
suites passed **75 tests in 12.15s**. These use real local Git/receiver execution
and substituted SSH; they do not prove production delivery or live Apache policy.
Remote PR reviews/CI and live delivery verification follow publication.

## 2026-10-13 — ordinary supersession and interrupted action receipts

The preceding actionable-feedback change landed as PR #115, squash
`54205104caa2549bbdfd4fef8a7cf009938e44a7`, after Luna/max and GPT-6.1-Sol/high
reviews and full current-head CI (2,312 passed, 31 skipped). The shared runtime
was refreshed to that merged snapshot before this separate task branch began.

This change stops stale ordinary work at safe boundaries and carries bounded
metadata for interrupted actions; see the current TOOLS contract. No bot/model
settings, grants, stored notes, end_cycle semantics or background-worker ownership
were changed. Development tests use temporary SQLite and mocked providers/Discord.
No live-model acceptance is claimed.

Local checks:

- Initial receipt/provider/reset/snapshot run: 72 passed, one test-fixture failure.
  The restore fixture inserted receipts without their source turns, and the
  snapshot integrity check correctly refused broken foreign keys. Added genuine
  source-turn fixtures; no production integrity check was relaxed.
- Expanded run: `uv run pytest -q tests/test_supersession.py
  tests/test_snapshots.py::test_selective_context_restore_clears_only_matching_engrams
  tests/test_addressing.py tests/test_progress_boundaries.py
  tests/test_response_recovery.py tests/test_end_cycle.py
  tests/test_background_handoff.py` — **130 passed**, 2 dependency deprecation
  warnings, 44.43 seconds. Covers in-flight action settlement, no pending sibling
  execution, operator interruption, repeated supersession, stable metadata,
  grant revocation, real token-budget omission without acknowledgement, and one
  accepted independent research job/completion without duplicate execution.
- Receipt unit cases cover repeated provider call IDs, matching memory proof,
  refusal/error/unknown outcomes, startup recovery, scope/cutoff/grant isolation,
  bounded partial acknowledgement and diagnostic failure. Provider cases verify
  the stop callback after slot acquisition and before retry without inventing a
  provider failure. Clean slate and selective restore clear only their scope.
- An integration check also traces source receipt IDs into the existing full
  operator turn/request inspection path, rather than only testing a journal row.
- Ruff lint and formatting pass. A preparation review caught interaction with
  private response recovery: the receipt notice must precede that recovery note,
  because existing public evidence masking owns the final message slot. The
  combined runtime test verifies private reasoning does not leak to public request
  evidence, messages or events.

Full current-head CI and Luna/Sol reviews will be recorded on the published PR.
They are not implied by these local focused results. Outstanding publication debt
is the current task until its commit is pushed and its PR exists.


PR #116 review follow-up: Luna independently demonstrated that new input during
idle provider retry backoff waited until the timer expired. The first version
promised a check before the next retry, not immediate wake-up, but configured
backoff can reach 3,600 seconds, so the parent accepted the responsiveness fix.
A new directed message now stops idle retry waiting at bounded 250 ms checks;
current work retains the full configured delay and active HTTP/tools settle.
The regression uses a 60-second delay and requires cancellation within 3 seconds
without another HTTP attempt or an invented provider failure.

Follow-up local validation: supersession/provider files **27 passed in 8.68s**;
then the non-shortened-backoff regression plus end-cycle compatibility file
**28 passed in 10.56s**. Only ordinary cycles supply the new owner callback;
end-cycle/slash callers retain the original provider wait behavior. Ruff lint and
formatting pass. Full fresh-head CI and both delta reviews remain PR gates.


## 2026-10-18 — task-scoped shell scratch and cache-aware guidance

Local evidence before publication:

- Runtime ownership, supersession, addressing, progress and ordinary runtime
  files: **100 passed in 37.82s**. Provider/delivery and scratch callbacks are
  mocked here; this is not live Discord evidence. Same-human/channel handoff,
  final/silence/failure cleanup, active/idle operator cancellation, configuration
  invalidation, preparation failure and delivery uncertainty are covered. Old
  prepared attachments are suppressed, never carried automatically.
- Real namespace runner/receipt tests initially produced **47 passed, 2 skipped,
  4 failed**. Three failures expected the old separate `/tmp` entry receipt; the
  fourth test filled scratch without freeing space for its EXIT trap. Assertions
  now match the shared tree and that probe removes its deliberate overflow file.
  The affected scratch/receipt suite plus actual Python package reuse test then
  passed **23 tests in 65.27s**, with `HORTATOR_REQUIRE_SANDBOX=1`. These run real
  bubblewrap, subprocess cleanup, byte quotas, entry monitors, package installs
  from a synthetic local wheel and saved-workspace rollback. Public package
  network checks are separate opt-in evidence, not implied by those results.
- Shared instructions/grants/effective-timeout and prompt comparisons: **8 passed
  in 2.51s**. Both changing scratch/attachment facts with fixed history and growing
  history with fixed settings preserve the prior stable instruction prefix.
  Schema equality holds for changing scratch usage/package budget. Operator
  timeout changes still update the effective validation maximum; round-dependent
  tool-list stability remains a separate deferred change. No upstream cache-hit
  or billing improvement is claimed from these local comparisons.
- Ruff lint/format checks and dashboard formatting/build pass. Static model
  guidance changes create a one-time rollout prefix change; mutable counters
  remain after transcript/current tool exchanges. No provider/CPA edits.
- Read-only disk audit: live data **12.424 GiB**, one existing requested backup
  **7.730 GiB**, checkout/dependencies **0.521 GiB**; combined **20.675 GiB**.
  Live DB **11.232 GiB**: requests 74.68%, events 22.85%; only 776 KiB freelist.
  Root filesystem 90% used with 46 GiB available, inodes 7%. No cleanup, new
  backup, browser intervention or RAM-pressure mitigation was performed.

Full CI and both independent open-PR reviews remain publication gates; their
current-head results and the exact restart timestamp belong to the PR and the
requested task-specific ignored audit report. Local evidence above does not
claim a full-suite pass or real bot delivery/provider validation.

Additional live sandbox evidence: `HORTATOR_REQUIRE_SANDBOX=1 HORTATOR_TEST_PACKAGE_NETWORK=1 uv run pytest -q tests/test_shell_runner.py::test_real_public_https_and_native_package_install` — **1 passed in 10.33s**. HTTPS via curl/wget, Git remote lookup, real `uv pip install six==1.17.0`, `pkg install zstd`, repeated native installation, and reuse of both packages in a second call succeeded. This is public package-network evidence, not live Discord/provider validation.

PR #129 review corrections: the parent accepted the retained-native-library
startup issue reported by Sol before its review was interrupted. Trusted worker
startup now excludes the task native-library directory, libseccomp loads from
the readonly baseline path, and only command processes receive native package
libraries. A real two-call regression leaves incompatible native library files
in scratch and verifies that the next supervisor still starts normally. That
probe plus guidance/prefix tests passed **9 tests in 5.62s**. Luna's wording
finding was also accepted: instructions now distinguish retained same-human
supersession from explicit cancellation. Its separate stale-facts candidate was
withdrawn after tracing generation reassembly and the separate compaction payload.

Owner subsequently requested moving all Hortator backups to the remounted
Storage Box at `/opt/remote-backup`. The destination was verified as SSHFS to
the existing Storage Box, and fresh archive/source verification is required
before removing the sole local copy. This is an explicitly requested relocation,
not an automatic backup or deletion policy; completion evidence belongs to the
task audit after it actually finishes.

After the loader-environment correction, real public HTTPS/Python/native package
installation plus next-call reuse and the normal saved-workspace pipeline passed
again: **2 tests in 15.06s**, sandbox execution required.

## 2026-10-18 — Per-bot shell admission and council concurrency

Replaced the global busy refusal with an owning-turn queue, default four council
slots and one active command per bot. Queued work has no job record, process or
workspace lease; grant revocation, supersession, cancellation and outer deadlines
prevent dispatch and record known unstarted actions accurately. Command/export
deadlines begin after admission. Mutable concurrency facts stay in the existing
prompt tail; shell schemas do not depend on queue state or the new global setting.

- `HORTATOR_REQUIRE_SANDBOX=1 uv run pytest -q tests/test_shell_admission.py
  tests/test_shell_concurrency_settings.py tests/test_shell_queue_integration.py
  tests/test_shell_runner.py`: **66 passed, 2 skipped in 82.73s**. The two skips
  are opt-in public package-network tests. Real bubblewrap coverage includes two
  different bots executing overlapping commands and committing separate saved
  workspaces. Controlled-worker tests cover eligible FIFO, per-bot serialization
  through export, capacity changes, failure release and joined shutdown.
- Broader runtime, supersession, progress-boundary, shell-lifecycle, action-receipt
  and agentic regression group: **87 passed in 32.82s**. Engine/registry tests use
  controlled tools/providers; they are not live Discord or provider evidence.
- Ruff lint/format, frontend Prettier, TypeScript and `git diff --check` pass.
  Full current-head CI and the two independent open-PR reviews remain merge gates.

Normal dashboard/API settings saves retain existing affected-turn cancellation;
the scheduler's direct capacity-change tests do not change that service contract.
No bot grants, per-command quotas, upstream provider settings or live data changed.

PR #130 review correction: Luna reproduced cancellation during cold readiness
before admission leaving an unknown action receipt despite no model command
starting. That boundary now records `executed:false` too. Engine/registry tests
cover both unfinished readiness and its shared-lock wait; with admission tests,
**27 passed in 5.94s**. Both reviewers independently found deadline wording drift;
current extension/operations guides now identify runner-owned timing after
admission. These are local fixture results, not live bot validation.


## 2026-10-18 — External shell audit recovery follow-up

Required scratch paths now repair conflicting entries without following their
link targets; cwd reporting uses a bounded drained pipe; missing default-venv
scaffolding is repaired in place. Pending scratch in another conversation
survives turn startup/preparation failure. Empty stale mountpoints are swept
only under the exclusive application runtime lock. Invalid saved-tree errors
name the relative path and rollback. Resource and saved-file policies are unchanged.

Before application to the canonical branch, isolated-source required-sandbox
coverage passed **34 cases in 113.92s**, followed by **2 additional setup-error
cases in 7.40s**. The selection covered cwd/timeout/cancellation, descriptor and
process cleanup, output/storage limits and retained-tree recovery. Separate
handoff/startup-lock coverage passed **36 cases in 33.91s**, with two existing
dependency deprecation warnings. These are real disposable sandbox and fixture
checks, not live bot turns.

A public conda-forge FluidSynth install and `fluidsynth --version` probe against
the exact patched worker succeeded in **11.036s**, with workspace commit true,
private scratch `XDG_RUNTIME_DIR`, and no saved-workspace symlinks. It still
reported unavailable SDL/PulseAudio playback; this verifies workspace handling,
not audio rendering or Discord delivery. The receipt and worker hash are retained
in the ignored dated shell-audit folder.

The common static lookup hint has a one-time prefix impact. Changing usage and
limits remain late facts; no provider-cache savings are inferred from local tests.
The recursive entry monitor is deliberately unchanged pending a design that
preserves directory-entry semantics.

Canonical combined check after applying both repairs on the task branch:
`HORTATOR_REQUIRE_SANDBOX=1 uv run pytest -q tests/test_shell_setup_recovery.py
tests/test_shell_scratch.py tests/test_shell_scratch_recovery.py
tests/test_shell_task_lifecycle.py tests/test_shell_admission.py
tests/test_shell_queue_integration.py`: **83 passed in 104.18s**, two dependency
deprecation warnings, no skips. Guidance/prefix tests plus the strengthened
preparation-failure assertion: **9 passed in 2.97s**. Ruff check/format,
`git diff --check`, frontend Prettier and TypeScript pass. Independent PR reviews
and current-head CI remain separate merge gates.

PR #131 review correction: Luna found the saved-tree failure text was also used
for disposable workspaces, which have no saved changes. The wording now states
that no workspace changes from the call will be saved. The error-path regression
covers symlink, hardlink and special-file failures in both modes: **6 passed in
18.29s**, preserving the prior saved sentinel. Ruff formatting was corrected
after this test run; no execution behavior changed.

## 2026-11-08 — Cheapseek replay and project-local T3 council trial

The first research round uses T3 delegates with actual returned selections
`claudeAgent/claude-opus-5-5` (`effort=high`), `codex/gpt-6.1-sol`
(`reasoningEffort=high`, `serviceTier=priority`) and
`muse/muse-wonder-full-1.0` (`reasoningEffort=high`). These are research reviews,
not open-PR approvals. Initial investigation-design scores: **Opus 6/10, Sol 7/10,
Wonder Full 6/10**. They reviewed evolving experiment snapshots; these scores do
not certify a final implementation or improvement. Their recommendations include
explicit operation-field guidance, stronger controls, raw response capture and an
independent held-out case. Later measured feedback is not yet recorded.
The project-local council/babysit skills replace the previous global protocol.
Both skill frontmatter validators passed.

Discovery replay of saved Sun request `req_a36f4582d29245a49f74` preserved the
saved JSON body and produced missing `operation` in **2/3** complete responses
(one shell call each, HTTP 200, reported model `deepseek-flash`). This is a
current-provider replay of saved, already-redacted evidence, not a reconstruction
of the original wire request or a historical backend guarantee.

A subsequent predeclared screen used all six order permutations of three arms,
one inference in flight, **18 requests**. Separate contemporaneous outcomes:

| Arm | Complete / attempted | Completions with missing operation | Missing-operation / nonempty shell calls |
| --- | --- | --- | --- |
| Unchanged baseline | 6/6 | 6/6 | 6/6 |
| Explicit JSON example in shell description | 5/6 | 5/5 | 5/5 |
| Redundant root conditional requirement | 6/6 | 5/6 | 6/7 |

The description arm had one HTTP-200 upstream stream error before a completion
boundary; it is not an argument success or failure. The schema arm produced one
valid action and one response containing two invalid calls. There were no
help-only/no-tool substitutions among completed responses. Generated shell action
content remained associated with the original task, but execution and end-to-end
quality were not tested. These counts do **not** show a convincing improvement.
Zelda request `req_9e1b2b41437e4260b421` remains reserved for held-out confirmation;
no winner is selected from this screen.

Independent reconstruction of argument fragments directly from all 18 consumed
stream captures exactly matched the runtime parser's strings. Seventeen shell
calls already lacked `operation` in upstream fragments. This rules out our
assembler dropping the field in these samples, not unobservable provider schema
rendering or backend changes. The first screen's six three-arm permutations were
balanced. A reviewer correctly identified bias for incomplete factorial schedules;
the next harness revision uses cyclic rotations to balance positions in N blocks.

Indexed event/request inspection also located first-shell omissions at request
round zero, including Sun `req_e867335c49cf466e89cb` (different day) and
`req_bb5f9c0510dc4a429c4b`. These have not yet been replayed. They address the
coverage gap between the selected second-round reproducer and Loki's first-call
failures without spending another provider's quota.

The evaluator now separates help, valid action, missing operation, other invalid,
no-tool responses and transport/provider/format/incomplete outcomes. Manifests
pin planned order, payload/source hashes and provider revision; ignored evidence
includes evaluator source copies and consumed decompressed response text.
Original runtime schemas remain the judge for every variant. Raw evidence stays
under ignored `audit/2026-11-08/loki-tool-failures/`.

Local checks: **86 passed in 17.32s** across tool-feedback and replay tests;
repository Ruff lint/format, verification-runner unit checks (4 tests), and
`git diff --check` passed. Mocked response tests are offline evidence, distinct
from the 21 real Cheapseek inferences above. No returned tool was executed, no
runtime configuration or application source changed, and the shared server was
not restarted. No Loki/Gemini benchmark or live prompt rollout was performed.

Second screening checkpoint: **32/32 complete responses** using eight balanced
blocks of four arms. The frozen final-system instruction is the only candidate
that meets the predeclared screening rule (at most one omission response versus
at least four in the concurrent baseline):

| Arm | Omission-bearing / complete responses | Missing-operation / nonempty shell calls |
| --- | --- | --- |
| Unchanged baseline | 8/8 | 9/9 |
| Operation-field description | 5/8 | 6/9 |
| Diagnostic root required | 7/8 | 8/10 |
| Final calling-convention instruction | 0/8 | 0/11 |

There were no transport/format failures, help-only/no-tool substitutions,
other-invalid shell calls or literal `YOUR_COMMAND` copies. One root-required
response mixed valid and invalid shell calls; success and error flags can overlap.
The diagnostic arm makes advertised `{}` help invalid and is not a deployable
candidate. Adding a root requirement alone did not resolve the omission here.
The instruction changes no tools or existing messages, and every response is
judged by the original schema. This supports a candidate for further tests, not a
production error-rate claim or proof of the model's internal mechanism.

The instruction text is frozen before independent validation. The planned cases
are Zelda `req_9e1b2b41437e4260b421` and different-day first-request Sun
`req_e867335c49cf466e89cb`, ten alternating-order baseline/candidate pairs each.
Those outcomes and the council's next assessment are separate from this completed
screening checkpoint. A shuffled, arm-blinded command-content review packet is
prepared in ignored audit storage; command execution remains out of scope.

The updated replay utility passes **11 tests in 1.08s**, covering balanced
four-arm schedules, schema equivalence with the explicit diagnostic exception,
help/action distinction, literal-placeholder flags, streaming captures and failure
accounting. Repository Ruff lint/format and `git diff --check` pass. The prior
86-test combined feedback/replay pass remains dated evidence for the earlier
screening revision; it is not relabelled as the later check.

Completed independent validation (40/40 responses complete, no transport/format
failures):

| Case | Arm | Omission-bearing / complete responses | Missing-operation / nonempty shell calls |
| --- | --- | --- | --- |
| Zelda, different bot | Baseline | 10/10 | 10/10 |
| Zelda, different bot | Frozen instruction | 4/10 | 4/10 |
| Sun, different-day first request | Baseline | 2/10 | 2/4 |
| Sun, different-day first request | Frozen instruction | 0/10 | 0/9 |

Zelda shows a partial reduction with four residual failures. Sun only just meets
the predeclared baseline-informativeness rule and has little power: responses
containing shell increased from 4/10 to 8/10 (nine candidate calls). Both Sun arms
also made ten valid web_fetch calls; the baseline made one valid dumb_search call.
This is not a demonstrated production reduction or an automatic quality win.
There were no help-only/no-tool substitutions or other-invalid shell calls.
Across discovery, both screens and both validation cases, **93 real Cheapseek
inferences** were made; returned tools were never executed.

Round 2 independently reviewed open PR #138 at `7ffef406b042132b307a96e8cc3a9a2d907fd8e7`.
PR scores: Opus **7/10**, Sol **8/10**, Wonder Full **8/10**. Separate readiness
scores for asking the owner about Loki: **6/10**, **7/10**, **6/10**, respectively.
These are assessments of the reviewed head/snapshot, not final approval. All three
blind screening-content assessments rated the instruction arm seven useful and
one partial; their judgments of other arms differed. No executed-task success is
claimed. Forty held-out responses have a separate blinded quality packet for the
next council pass, including the Sun tool-choice shift and stop-order ambiguity.

Review corrections restore explicit merge-head pinning/result verification and
leave service tier at the caller's configured value. The evaluator now closes
SQLite deterministically, accepts NULL request context, distinguishes HTTP status
errors from transport failures, records/raises evaluator failures before any more
paid calls, and detects mandatory-selector absence without matching English error
text. Example commands are quality flags, including `pwd` and schema examples;
they are not rejected automatically. A committed aggregator records its input-file
and evaluator hashes and excludes incomplete/error responses from completion rates.

The freeze hash was correctly computed over the full appended role/content JSON
object with sorted keys and default JSON separators; it was not a content-only
hash. A separate verification artifact documents that derivation without changing
the original plan. Both held-out payloads preserve the original messages/tools
and the exact frozen appended message. Reclassification of **89/89 complete
controlled responses** using the corrected evaluator preserves every category;
zero exact command-example matches were found. The earlier three discovery
responses retain their original separate format/evidence.

Current focused suite: **17 passed in 0.97s**; repository Ruff lint/format passes.
These are offline checks and evidence reanalysis, with no further paid inference.
Current-head CI, council delta review and Haiku/Luna triage remain merge gates.

## 2026-11-08 — Loki transfer benchmark preparation

Owner authorization follows PR #138's three completed council rounds. Prepared
`--study loki` for the existing `fortysixstelvio/gemini-3.8-flash-high` model,
preserving the default Sun/Zelda Cheapseek scope. The Loki study requires the
matching saved row/body model, text-only messages and exactly ten paired
baseline/instruction blocks. No provider slug, configuration, runtime validator
or live prompt is changed. The existing credential boundary is unchanged.

Read-only case selection initially found an image-bearing request whose saved
`hortator_image` part contains metadata rather than provider image input. It was
excluded before any inference, with the initial selection preserved in private
audit evidence. The final cases are the most recent eligible text-only omission
requests from distinct turns: an article-reading request following failed fetches
and a first-request domain-status investigation. They have the same shell schema
and different immediate tasks, but share much conversation history.

The private `audit/2026-11-08/loki-benchmark/benchmark-plan.json` locks request/body
hashes, frozen instruction, schedules, denominators and task-specific quality
rubrics before calls. This checkpoint contains no Loki inference results.
Focused evaluator tests: **30 passed in 1.01s**, including explicit study/model
scope, rejection of incomplete media evidence, fixed experiment shape, malformed
context and examples handling. Returned tools remain unexecuted. The shared
runtime continues unchanged; no restart is needed for this operator utility.

### Completed Loki inference benchmark; quality review pending

All three initial reviewers inspected open PR #139 at
`db1fbc6f5daf1f8ae27293c138f183022f717d2f`: PR scores **9/10 each**;
experiment-start readiness Opus **8.5/10**, Sol **9/10**, Wonder Full **9/10**.
No blockers. Before inference, preserved a clarification defining new-error and
multi-rater relevance thresholds and verified case-b's instruction-first order
against its locked schedule. The original plan was retained unchanged.

Exactly **40 Loki inference attempts completed**, with no retries, transport,
HTTP, provider, format or incomplete-response outcomes. The unchanged requested
slug was `fortysixstelvio/gemini-3.8-flash-high`; every response reported
`gemini-3.8-flash-n`. This is reported transport identity, not proof of a pinned
backend or a reason to rewrite the model slug.

| Case | Arm | Omission-bearing / complete responses | Missing-operation / nonempty shell calls | Responses attempting shell |
| --- | --- | --- | --- | --- |
| Article research, after failed fetches | Baseline | 8/10 | 8/8 | 8/10 |
| Article research, after failed fetches | Frozen instruction | 1/10 | 1/8 | 8/10 |
| Domain-status investigation, first request | Baseline | 10/10 | 10/10 | 10/10 |
| Domain-status investigation, first request | Frozen instruction | 1/10 | 1/10 | 10/10 |

Neither case introduced other-invalid calls, help-only or no-tool responses.
Non-shell calls were valid search/fetch calls. Both cases meet the predeclared
syntax-reduction threshold; residual omissions remain in both. This does not yet
establish overall success: the separate shuffled 40-response quality packet
awaits all three independent assessments under the pre-inference rubric.

Offline verification reproduces both aggregates and their summary/source hashes,
the frozen candidate and exact planned payloads/order. Independent reassembly of
the captured upstream arguments matches all **40/40** reconstructed responses;
reclassification preserves every recorded category. Missing selectors are already
absent in upstream argument fragments. Raw private evidence and the blinded packet
remain in ignored `audit/2026-11-08/loki-benchmark/`.

These selected contexts share substantial history and one shell schema; counts
are not production error-rate estimates. Tools were never executed, live prompts
remain frozen and the shared runtime was not restarted. The results commit only
records measured evidence and corrects the documented case-b order; it does not
change the tested evaluator. Its PR checks and delta review remain merge gates.


## 2026-11-08 — Shared shell guidance implementation (pre-PR checkpoint)

The owner authorized the tested final-message convention for all eligible bots
and providers, with monitoring, and rejected a bespoke Loki/Gemini handler or
new opt-in trial. Implementation adds the shared editable
`runtime-shell-call-guidance` default, gated by actual advertised shell presence.
The default text equals the frozen evaluator instruction byte-for-byte. Earlier
messages/tools remain unchanged with time held constant; all request estimates
include the final message. Restricted/tool-free requests omit it. Recovery input
and action receipts precede the convention; public evidence masks the exact
recovery message object rather than assuming it is last.

Focused offline checks: **64 passed** across shell-guidance, reporting,
prompt-layer and response-recovery suites. They cover ordinary/slash/panel
assembly for multiple bots, exact prefix preservation, default/edited/empty
prompt controls, absent-shell requests, Engram/recovery/receipts, transport retry
identity, one-use recovery lifetime, private evidence isolation and accounting.
The report tests distinguish incomplete responses, malformed arguments, help,
no-tool responses, missing-operation calls and unknown/zero cache counts. An
initial prefix test needed its fixture clock frozen correctly; no runtime
change was needed for that fixture failure. Full gate/current-head council and
live rollout evidence are separate from this checkpoint.

Post-hoc cache inspection of the completed inference experiments (no new calls):

| Loki case | Median cached share baseline | Median cached share instruction | Additional input tokens |
| --- | --- | --- | --- |
| Article | 99.15% (9 reported, 1 unknown) | 99.09% (10 reported) | 135 |
| Domain | 99.13% (10 reported) | 99.08% (10 reported) | 135 |

One domain instruction sample reported 11.36% cached tokens. Cheapseek added
121 input tokens; repeated warm requests in both arms retained cache reuse.
These fixed-body replays do not establish live cache equivalence. Provider cache
reuse can vary with timing, prefix processing and routing. The analysis is in
ignored `audit/2026-11-08/loki-benchmark/cache-followup.json`.

Read-only pre-deployment ledger report, 2026-11-07 23:00Z through
2026-11-08 08:45:56Z: Loki had 59 complete shell-eligible attempts, 27 shell
responses and 7 omission-bearing responses (7/27 nonempty shell calls).
Cache counts were available for 57 attempts, unknown for 2; median cached share
97.48%, minimum 11.25%. Sun had five eligible complete responses and no shell
calls, so its omission denominator was zero. This is ordinary observational
traffic, distinct from the selected failure replays. No after-deployment result
is claimed here. Private aggregate: `audit/2026-11-08/shared-shell-guidance/before.json`.

The reporting command is documented in OPERATIONS. It opens the existing ledger
read-only, emits aggregates and performs no provider calls, vault access or
returned-tool execution. Counts support operational follow-up; task relevance
requires trajectory review. Required PR review and CI outcomes are recorded at
the actual reviewed head in its PR description.


### Council follow-up: reporting precision

The follow-up leaves all runtime modules and the frozen convention unchanged.
It records malformed stored-envelope skips separately while still propagating
classifier/evaluator failures; adds role to the content-hash cohort; labels
cache/input/TTFT metrics as attempt-based; and reports finish-reason counts so
missing/nonstandard completion boundaries are visible. Operations now separates
pre-rollout and subsequently disabled/empty guidance windows and includes Engram
missed updates in observation. Recovery wording honors operator role edits.

**18 focused tests passed** for the updated reporting/guidance suites, including
multi-call denominators, role-only edits, failed/nonstandard completion metrics,
malformed-row counts, evaluator-error propagation and receipt-only wire placement.
Ruff and diff checks passed. The ongoing full local suite began on the original
runtime implementation; it is not new-head evidence for this reporting delta.
Required new-head CI and council delta review remain separate gates.

A second read-only report over the identical pre-deployment window reproduced
all prior call/cache denominators: 66 generation rows scanned, no malformed rows,
Loki finish reasons 44 tool_calls / 15 stop and Sun 1 tool_calls / 4 stop. Thus
no omission samples were excluded for a nonstandard boundary in this window.
The original report is preserved; follow-up is ignored
`audit/2026-11-08/shared-shell-guidance/before-v2.json`.


Final reporting correction validates the raw `tool_calls` value before treating
only missing/null as empty; falsey non-list values are explicitly malformed.
`rows_without_shell` now reconciles all scanned rows with grouped and skipped
rows. **25 focused reporting/guidance tests passed**, with lint/format/diff checks.
The same baseline window reconciles exactly: 66 scanned = 64 eligible attempts
+ 2 without shell + 0 skipped. Runtime modules remain identical to the initial
reviewed implementation. No additional inference or live-effectiveness claim.

## 2026-11-17 — T3 review model catalog

T3 listed `codex/gpt-6.2-sol` for the council and `codex/gpt-6-luna` for triage.
Both advertise `reasoningEffort: high`, as does `muse/muse-wonder-full-1.0`.
The `claudeAgent` instance listed `claude-opus-5-5` and `claude-haiku-5-5`
with `effort: high`. All three provider instances reported support for
cross-provider delegation. The open-PR review record tracks actual delegate runs.


## 2026-11-24 — Project-owned four-provider council

The project council adds `antigravity` / `gemini-4-neon` with explicit
`thought_level: high`. A live T3 catalog query confirmed that exact target,
its high option and cross-provider delegation support. The catalog also exposes
an orchestrator variant and an OpenCode route; neither is the selected member.
Actual delegate execution and current-head review results belong in the open PR
record, not this catalog-only evidence.

The skill now defines project precedence, forbids replacement/synchronization
from global skills and global fallback, supplies a scoped implementation brief,
keeps reviewed source stable, records findings across rounds for every reviewer,
and separates implementation approval from merge readiness. Current roster
references were updated; dated three-member research records remain historical.
Haiku/Luna triage, merge pinning, owner holds and prompt restrictions remain.

Local checks: the skill-creator validator passed for council and babysit-pr;
relative file links resolve; `git diff --check` passed. No application tests were
run for this documentation-only change. The global council's SHA-256 remained
`06464b38389a10c16087feffdf32dd007c826a7a97ea2993bc9737c05ae76c94`;
Codex/Claude discovery links still point to `/home/codexy/.agents/skills/council`.
The project skill remains a real directory, not a symlink.

PR #142 was verified merged at the prior checkout head; fetched main and checkout
had identical trees before creating the new task branch. Startup-captured runtime
metadata still identifies `38f84715ee82951f20a827e76a91429fb1df5d0e`; its differences
from the new base are instructions/docs only. Runtime code is unchanged, so no
build, restart, bot configuration or provider inference was needed for the edit.


PR #143 round-1 follow-up: all four delegates returned independent implementation
approvals (9/10 each) on `69c6785a3f890dea1ceaaa0513620f83a0277f59`, including
Neon through the exact requested Antigravity target/high option. This establishes
a completed Neon review, beyond catalog availability. Those scores cover that
head only; the correction head requires its own delta review and CI.

The correction preserves the prior merge contract (completed review by all four,
no unresolved valid blockers, required checks; owner resolves stalled disputes),
adds explicit unavailable-member escalation, repeats independence and the closing
status line within the brief, and uses a three-dot PR diff with separate base
integration inspection. Trial procedures are explicitly historical/non-renewing
and refer to the current council roster for new authorized work. Skill validators,
relative-link checks and whitespace checks passed again; no runtime change.


Owner-requested presentation follow-up: the project council now requires compact
inline T3 HTML status tables for all council rounds and workflow milestones,
including explicit head/round, historical evidence, reviewer verdicts and gates.
The global skill remains separate. The skill validator and whitespace check
passed for the instruction change. Live rendering is validated in the PR's chat
record; this does not claim application tests, runtime changes or approval of
the new head from earlier review rounds.

## 2026-11-25 — Council self-review follow-up

Read the owner-referenced T3 maintenance thread through its final installation
report and inspected the current global skill as comparison evidence only.
The global review ended after thirteen rounds with three final READY results;
Sol's seat used a one-task owner exception, not a four-way final approval. That
exception and the global snapshot/publication/merge rules were not imported.
The global file read in this pass had SHA-256
`938959f46a71e20b9103f908eece65bc40afb550e1640cefa3a1113b81266994`.
This is an at-read observation, not a promise that external maintenance stops.

PR #143's interrupted R3 tasks were confirmed ended before further edits; no R3
verdicts are claimed. Required CI passed on `ca5aef2da2160f69b244885080eb74ebdc72a6d7`,
which does not certify the subsequent head. The follow-up adds local review
modes/surfaces, explicit data-loss/test correctness criteria, governing-rule
checks and bounded invalid-result handling. Both skill validators and whitespace
checks passed. The compact T3 status table preview measured 284px at 728px width
and rendered successfully; mobile sizing was also returned by the renderer.
No application tests, runtime reload, bot changes or global writes were needed.
Whole-skill and actual-open-PR council review of the follow-up remain required.

PR #143 R4 completed on `2887b68b1d2662990915f0c49977273924e2741b`:
Sol, Wonder Full and Neon approved at 9/10; Opus scored 8/10 and blocked on the
new one-round research mode conflicting with retained iterative research.
The parent accepted that blocker despite three approvals. The correction
separates ideas/research and scopes scoring, iteration and PR writes by mode;
it also makes governing-rule fields, distinct delegate-attempt IDs, wrong-head
retry handling and parent-owned HTML reporting explicit. All four R4 reports
had arrived before editing. Both skill validators and whitespace checks pass
for the correction; these are documentation checks, not application or runtime
validation. R4 verdicts do not certify the next head; its review and CI gates
remain separate. No global files, runtime configuration or research spend changed.

R5 completed on `415a30cc83ab5ad82c0128ffde18bb9399bb41ca`: Opus/Wonder Full
approved at 9/10 and Neon at 10/10; Sol blocked at 8/10 on the experiment-budget
stop wording. The parent accepted the issue: the cap stops new experiments,
not authorized analysis and council assessment of already collected evidence.
The correction states that distinction and aligns OPERATIONS/AGENTS reporting
with the skill's modes, retaining implementation-PR evidence and merge gates.
Both skill validators and whitespace checks pass; no application tests or
runtime/global changes. All R5 reviews finished before these edits. New-head
review and CI remain pending; R5 approvals are historical only.


## 2026-11-25 — Shared validation summaries and zero-offset fetch

Read-only diagnosis of Loki event #189686 found a fetch call with offset=0; the
validator rejected that field and the next model turn removed it, producing an
HTTP 200 fetch (#189692). The same failure/recovery occurred at #189337/#189343.
The stored outgoing tool schema already carried the conditional restriction;
no provider-side schema interpretation was inspected. A bounded 10,001-event
window contained 36 Loki web_fetch starts, 31 completions and 5 failures: two
missing/unavailable document handles, one empty URL, and these two offset errors.
This is diagnostic evidence, not a measured post-change model success rate.

Implemented the owner's shared fix: console field/rule/explanation summaries
(up to three, with count and execution flag) survive large-event compaction;
full ledger/model feedback is retained. web_fetch advertises offset scope without
a default and accepts explicit numeric zero for fetch, including implicit-fetch
URL calls. Nonzero/wrong-type offsets still fail before download; other operation
contracts, grants and snapshot boundaries remain unchanged. No bot/provider
configuration, custom Loki handler or unrelated prompt change.

Validation: 192 focused tests passed across test_console, test_fetched_documents,
test_tool_feedback and test_http_evidence; an additional five-case operation-schema
check passed after adding refetch's retained zero-offset rejection. Tests exercise
two bot identities, the advertised schema and registry, first-chunk/continuation
semantics, no-network invalid calls, multiple validation errors, fallback messages,
large-event summaries, existing credential redaction and terminal escaping,
unchanged ledger data and complete web URLs. Ruff lint/format and whitespace
checks pass. An initial new large-event test failed because console event
compaction removed structured errors; the summary now survives that path and
the rerun passes. Logs: ignored audit/2026-11-25/tool-validation-feedback.

These are isolated synthetic tests, not live Discord/provider acceptance.
Current-head remote CI, four-provider council review and deployment are pending
at this entry; the runtime remains on startup-captured 38f84715ee82.


### PR144 round-1 correction — replay redaction and evidence directions

R1 at 56339016ffb661528a4bb5e58aab00dfd16fd67c: Opus, Wonder Full and Neon
approved at 9/10; Sol blocked at 8/10. The parent reproduced Sol B1: large-event
compaction saved an already clipped validation message, so registering a matching
credential later could leave its unmatched prefix visible on replay. All four
readers finished before this correction. The earlier approvals are historical.

The console now retains at most three errors' whole path/rule/message strings
(up to 4,096 characters per field) separately from its cached event preview.
Oversized fields are omitted whole with an evidence hint; current vault redaction
runs before display clipping on every render/replay. This preserves the existing
redaction policy rather than adding a content filter. Full event/model data is
unchanged. Path/message errors without a rule (attachment preparation) now get
a useful summary; single explanations can use the 420-character summary budget.
The runbook now distinguishes f's potentially truncated preview from stored T
evidence/ledger inspection. The reviewed shared zero-offset fetch schema is unchanged.

197 focused console/fetched/tool-feedback/HTTP-evidence tests passed on this
correction, including late credential registration/replay on compacted and
noncompacted events, whole-field omission with stored-evidence recovery, and
rule-less attachment diagnostics. Ruff lint/format and whitespace checks pass.
The local full CI-suite run began on R1 and overlaps this source correction;
it is diagnostic evidence only, not certification of this corrected head. New-head
remote CI and all-four delta review are required. No runtime reload or paid
inference occurred. Logs remain in audit/2026-11-25/tool-validation-feedback.

Pre-existing follow-ups from R1 are recorded in the PR: malformed object-valued
URL can make repeat-grouping unhashable; reused call IDs can group different
validation causes; WEB_READING's operations table omits the existing read_response
row. These are not introduced by this patch or the cause of the observed
zero-offset failures, and were not silently folded into this correction.

### PR144 round-2 correction — concise schema diagnostics without value echoes

R2 at cd8ee9109187ce968363f7679165a97c9a8e5583: Opus approved at 9.5/10,
Neon approved at 9/10; Sol and Wonder Full blocked at 8/10 on the same B2.
All four completed before edits. B1's literal-value replay correction held, but
JSON Schema's Python-repr messages could encode a registered credential and
bypass existing exact-value redaction when copied into the new ordinary line.
The parent reproduced that path with synthetic web_fetch length/type feedback.

Concise summaries now use field/rule diagnostics and recognized schema type
names, never copied rejected-value messages. Type-error feedback gains additive
expected_types metadata; original messages, usage, validation outcomes and stored
evidence remain. Rule-less errors identify the field and direct the operator to
stored evidence. Whole bounded paths/rules still receive current vault redaction
before clipping, including on replay. Vault policy and detailed-view behavior are
unchanged; this corrects the new diagnostic construction, not publication policy.
The in-memory T fallback comment now reflects its existing metadata behavior.
The shared zero-offset web_fetch schema is unchanged since R1.

212 focused console/fetched/tool-feedback/HTTP-evidence tests passed, including
12 registered-before/after capture, compacted/noncompacted backslash/quote/control
credential cases using real web_fetch validation; late path redaction, terminal
escaping, stored-evidence identity, and schema-derived expected types also passed.
Ruff lint/format and git diff --check pass. Log:
audit/2026-11-25/tool-validation-feedback/r3-focused.log.
The earlier full local CI command exited 0 (2,927 passed, two explicit live-install
skips), but started at R1 and overlapped R2 edits; it remains diagnostic evidence,
not final-head certification. New-head checks and all-four review are required.
No runtime reload, live model calls or new paid experiments occurred.

The pre-existing f detail_preview clipping limitation reported in R2 remains a
separate follow-up, alongside the R1 repeat-grouping and documentation items.
This correction does not change those older evidence-view paths.

### PR144 round-3 correction — preserve specific JSON and batch causes

R3 at c35ac9abd29ac10840c5c66a69b89eea7f573b43: Sol approved at 9/10;
Wonder Full and Neon approved at 9.5/10; Opus blocked at 7.5/10 on B3.
All four confirmed the earlier B1/B2 corrections. Opus found that the static
JSON/batch descriptions hid causes already shown by the base, and mislabeled
budget/configuration refusals as invalid combinations. Parent reproduced with
real syntax_feedback and a synthetic runtime-shaped budget event. All four
reviewers finished before this correction.

JSON and batch error records now retain the existing top-level error display,
including its redaction, escaping and compaction behavior. Schema-error summaries
still avoid copying rejected-value messages. The runbook now calls these schema
paths rather than promising a specific field name when validation reports `$`.
No new required-field metadata or unrelated explanation tuning was added.
Twenty regression cases cover five real parser failures and five runtime-shaped
batch causes, with/without compaction, initial render and replay, and unchanged
ledger data. Mixed batch/schema feedback retains the primary batch cause.

The parent stopped its owned R3 full local gate before edits (exit130 after about
48% of pytest, no test failure reported) because the new head needs its own gate.
This is an interrupted check, not a pass or a discovered code failure. Runtime
remains unchanged; no live provider experiments occurred. R4 focused-check and
current-head review results are recorded separately below and in the PR.

R4 validation: 232 focused console/fetched/tool-feedback/HTTP-evidence tests
passed in 48.81s; Ruff lint/format and git diff --check passed. Evidence:
audit/2026-11-25/tool-validation-feedback/r4-focused.log. These offline results
cover the new JSON/batch preservation cases and all prior B1/B2/shared-schema
regressions; they do not certify live model behavior or the pending full gate.

## 2026-12-18 — Shared compaction and recall guidance

The focused prompt, transcript, compaction, context responsiveness and memory
snapshot suites passed 160 tests. The new cases check both compaction formats
with a mocked provider, inspect the retained summary and assembled recall
request, and check a custom override and edited wrapper after reseeding.

On the existing installation, the owner control API updated the three shared
records, removed the two trial selections from each of the two trial bots and
retired the two unreferenced trial templates. Readback matched the new seed text.
Local rendering with the saved configuration and a synthetic summary resolved
11 shared recall wrappers, five structured and four conversation compaction
defaults, and two owner-selected compaction overrides. The remaining bot settings,
profiles and other prompt records matched their pre-change values. The control
window recorded five updates and two deletions with no cancellations. The
running process remained on its startup build. No live compaction, model call
or memory rewrite was requested for verification. Model behavior with the
shared wording remains unmeasured.

## 2027-01-01 — Project council and PR triage

T3's catalog listed all five configured models with the requested high-effort
options. The triage targets were `codex` / `gpt-6.2-sol` for feedback and
`claudeAgent` / `claude-sonnet-5-6` for CI. Both project skills passed
frontmatter validation, and local links, heading anchors and whitespace checks
passed. The council license and HTML and Markdown templates match the global
source. Global file hashes were unchanged. No delegates or PR watch were
started for this configuration check.

## 2027-01-01 — Shared tool batch and budget feedback

An offline reconstruction paired three earlier exchanges from sanitized
request snapshots with 12 complete stored filesystem rejections. Both projections
used the same input and a 120,000-character limit. The earlier code used
119,429 characters, dropped all three older exchanges and paged one report.
The new projection used 38,681, kept all three exchanges and all 12 error
lists, and showed one usage object plus 11 references. The live historical
request used 119,838 characters. Sanitized snapshots omit private continuation
text, so the reconstruction is approximate.

An isolated source copy passed Ruff and 322 focused tests. Mocked requests
verified per-round caps, distinct read/write examples, intact evidence and
first-start forecasts against the next request. With 10 rounds available,
the tested settings of 20, 2 and 0 left 20, 9 and 9 rounds. Tests also covered
switching starters, terminal requests and recovery from the original JSON.
No live inference call tested whether models change their behavior.

The first review found that an oversized document receipt can lose its
start marker during paging. A background handoff can also close tool work.
The revised preview requires runtime confirmation and continued tool access.
The underlying start and budget rules are unchanged. Usage references now
require an actual size saving. Workspace help names both read signatures.

After the correction, 20 focused tests and 18 offline bot, context and
protocol combinations passed. Eight synthetic cases near the inline limit
kept tiny usage intact and shared larger entries. The reconstruction again
used 38,681 characters and preserved all 12 error lists. We interrupted the
earlier full local run to test the revised commit. That run does not count
as a pass.
