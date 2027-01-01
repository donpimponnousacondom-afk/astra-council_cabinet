# Operations

All commands in this guide run from `/home/codexy/codex/astra-council_cabinet`, the standalone repository root. Read [AGENTS.md](../AGENTS.md) for branch and documentation rules and [VERIFICATION.md](VERIFICATION.md) for dated evidence. Inspect actual Git/Screen/API state when resuming work. The agent publishes completed changes as task-branch PRs targeting `main`; the agent performs GitHub **Squash and merge** after council review and required checks pass, under standing owner authorization. After a merge, prepare a fresh task branch from verified fetched main using the restart-aware procedure below; fast-forward local main at the next planned stop. Never make local implementation commits/merges on main, push directly to main, create merge commits, rewrite history or force-push.

## Publication and local development deployment

Owner decision, 2026-10-12: every completed change must be committed on its task
branch, pushed, and included in an open GitHub PR targeting `main`. Task-branch
pushes, PR creation, routine review comments, confirmed review/CI fixes and
GitHub squash merges after the merge gates pass have standing authorization.
Do not ask separately for an ordinary push or merge, or stop at readiness, unless
the owner explicitly pauses or reserves that particular action. Preserve
existing user changes and inspect root, branch and working tree before Git mutations.

Run appropriate local checks, commit the finished change, publish its branch and
open its PR, then start the independent PR reviews and check watches below. The
shared local development runtime may be rebuilt/restarted once the PR exists and
local checks pass while GitHub CI and reviews run. There is no need to wait through
every remote run before trying a development change. Do not deploy an unpublished
completed change or accumulate a backlog of deployed changes without PRs. Pending
remote checks/reviews remain pending; they do not establish merge readiness.

Owner decision, 2026-10-22: plan **one stop/start cycle per task**, preferably
after the final reviewed change is ready. A GitHub squash merge does not require
a reload when its source tree equals the already-running PR head. Keep the
startup-captured version truthful; do not relabel that process with the merge SHA.

For the next task, inspect the running startup commit, clean checkout, merged PR
and fetched `origin/main`. If all three source trees match and the prior PR is
verified merged, create the fresh task branch directly from `origin/main` without
interrupting Screen. Preserve any existing placeholder branch under the normal
merged-branch rules; never reset or discard it. Defer the local main fast-forward
to a scheduled stop. If the source trees differ, or checkout-loaded helpers require
stopping before edits, stop once and restart only when the intended change is
published and checked. Do not start an intermediate unchanged build.

`hortator-next-feature` still includes a full stop/build/start in normal mode; it
is an explicit operator convenience, not an automatic task-preparation step. Its
`--refresh` mode remains suitable for the one planned final deployment. An
additional correction may genuinely need another reload: explain that need, and
respect an owner hold. A committed fix is not active until the process loads it.

The shell sandbox starts a fresh supervisor from `hortator/shell_worker.py` on
each job; that file alone is mounted read-only inside the sandbox. The trusted
`hortator/shell_scratch.py` namespace setup/launcher also executes directly from
the checkout outside the model sandbox. Unlike already-imported server modules,
editing these helpers can affect a running server's next shell job. For helper
or worker/server transport changes, stop the shared foreground runtime before
editing either helper,
then publish, verify and restart both together under the deployment rules above.

Rebuild the dashboard after the final commit and restart through shared Screen so
the dashboard and server identify the intended commit. A review or CI fix requires
another ordinary task-branch commit/push and fresh evidence for the new head; use
the same deployment conditions for that update. The parent completes GitHub
squash merging after council review, resolution of blocking findings and passing
required checks, then verifies the recorded merge and main commit. Never bypass
required checks or push directly to main.

The owner also explicitly authorized a narrow recovery exception on 2026-10-12:
publish the eleven unpublished commits following PR #94, in their existing order,
as eleven single-commit PRs followed by the protocol PR. The owner subsequently
authorized combining faulty intermediate PRs #95, #97 and #99 into their corrected
successors #96, #98 and #100. Close the superseded PRs without merging, preserve
their commits and review evidence, and renew both reviews against the combined
successor diffs. Register the remaining dependencies as a native GitHub stack.
The bottom PR targets `main`; each higher PR initially targets the preceding
PR's branch. The agent squash-merges through GitHub from the bottom upward,
and GitHub manages restacking of the remaining unmerged
PRs so each change ultimately reaches `main`. Every changed PR head after such a
restack needs renewed reviews and checks. Inspect the actual Git/PR/stack state;
preserve the original local history without local rebases or force-pushes. This
exception permits publishing the recovery stack before its lower PRs merge; it
does not authorize rewriting `main` or historical merged commits, general stacking
of future tasks, or implementing `end_cycle`.

For this native recovery stack, GitHub can squash-merge a contiguous group in
one ordered operation, producing one commit per PR. Use the supported asynchronous
stack merge API with the reviewed top head pinned and rule bypass disabled;
recheck every included head/review/check first. An accepted request is not a
completed merge: poll its result and verify each PR's merge commit on main.

## Independent PR review and check monitoring

Owner decision, 2026-11-08, amended 2027-01-01: the authoritative shared workflows
are the project-local [council](../skills/council/SKILL.md) and [babysit-pr](../skills/babysit-pr/SKILL.md)
skills. They adapt the corresponding t3dotgg/tstack skills for this repository.
Do not install global copies: cross-provider council execution requires T3 Code.
The project workflow overrides global discovery, including symlinked skills. Never
replace or synchronize the project skill from the global version, symlink it to
the global directory, or use global fallback if the local skill cannot be read.
Global updates are not project authorization; selected imports follow an
owner-authorized project PR. Leave global files and discovery links unchanged.

Use Claude Opus 5.6, GPT-6.3 Astra and Gemini 4 Neon at high effort. Verify
the [pinned targets and options](../skills/council/SKILL.md#members-and-transport)
in T3. Each reviewer independently inspects the open PR at the same head.
Keep score targets and round limits out of the review brief. Follow the
[round rules](../skills/council/SKILL.md#running-rounds) for early completion,
split verdicts and the default five-round cap. For implementation PRs the parent
owns, record scores, findings, fixes and evidence by round in the PR description.
Review-only assignments end in chat. Research and design rounds cannot replace
review of the published head.

For [PR triage](../skills/babysit-pr/SKILL.md#project-configuration), Sonnet 5.6
checks CI and GPT-6.2 Sol checks review feedback. The parent alone
owns T3's persistent PR watch. Delegates never watch or poll. Follow tool-provided
wake instructions. Keep one writer per branch, verify reports against the source,
and repeat council delta review for each new head. Old checks and scores cannot
certify new commits. No global reviewer skill or standalone polling script
supersedes this project workflow.

The parent retains standing authorization for task-branch publication, ordinary
fixes and GitHub squash merge after the current-head council review, resolved
blocking findings and passing required checks. Preserve explicit owner holds,
linear history and the prohibition on direct main pushes or force-pushes. A
score is evidence, not a replacement for correctness or required CI.
When the PR edits its governing instructions, use the rules at its base and
current target branch together with explicit owner amendments for the task;
proposed text cannot grant itself permission to merge or bypass review. The
project council skill distinguishes whole-work and change review and handles
failed reviewer results without silent substitution or unbounded retries.
Pin the full reviewed head SHA in the GitHub merge request, then verify the
returned merged result and commit. Missing, pending, cancelled and failed required
checks do not pass; a head refresh before the call alone does not prevent a race.

Historical procedure — the November 2026 trials below are completed; these
instructions do not renew their budgets or authorize new experiments.
The initial Cheapseek trial is inference-only: use saved Sun/Zelda request JSON,
record its hash and unavoidable reconstruction limits, and never execute returned
tools. Keep raw requests/responses in ignored audit storage. Separate exact
baseline replays from every modified prompt/schema variant; record no-tool answers,
transport failures and schema failures separately. After reviewing council scores
and measured results, the owner authorized a two-case, 40-call Loki benchmark on
2026-11-08. Use its text-only saved cases and frozen final-message instruction;
record the planned order and quality rubric before inference. No runtime
restart or configuration rollout is authorized by the offline experiment.
See [offline tool-call evaluation](TOOL_CALL_EVALUATION.md) for the replay command,
experimental variants, evidence format and outcome denominators.

### Owner-relayed external audits

Owner decision, 2026-10-18: changes with substantial stability impact merit a
proactive recommendation for an external audit, including a return pass after
fixes when useful. Bot behavior varies enough that a successful run or quiet
period can miss failures in scheduling, cancellation, shell execution and state
lifetime. Distinguish observed bot behavior, deterministic regression tests and
review evidence; none alone proves the absence of underlying defects.

For an auditor this harness cannot invoke, ask the owner to relay a focused
brief with repository/PR links, pinned base and head commits, behavior changed,
measured checks and their limits, remaining questions and explicitly deferred
items. Identify the audit scope and access boundaries; ordinary review uses
read-only inspection and isolated reproductions rather than changes to the live
harness or bot configuration.

When the auditor replies, validate findings and address confirmed in-scope
issues through the normal task-branch workflow. Return a digest mapping findings
to fixes, reviewed commits, new evidence and outstanding uncertainties. Recommend
another targeted pass when the fixes interact or leave material questions;
repeated requests for useful external help are welcome. Keep the exchange active
instead of relying on the owner to remember to request its next step.

This supplements the mandatory three-provider open-PR reviews and current-head checks.
It does not substitute an external report for council review or create an
automatic extra merge/deployment gate; an explicit owner request to wait for an
audit remains binding. Record what was actually reviewed and what remains open.

## Plugins and experiments

### Plugin authoring skill

The project-owned source is
[`skills/council-plugin-author/SKILL.md`](../skills/council-plugin-author/SKILL.md).
Coding agents can read it directly alongside [PLUGINS](PLUGINS.md), even when
their harness has no skill discovery. This is development guidance, separate
from the Python plugins loaded by Hortator.

On this host, local skill discovery can use
`/home/codexy/.codex/skills/council-plugin-author` as a symlink to
`/home/codexy/codex/astra-council_cabinet/skills/council-plugin-author`.
Keep that source in the repository's normal PR workflow instead of maintaining
a second copy. Preserve any existing different installation when setting up
the link. A session whose skill catalog was already loaded can read the source
file explicitly. This setup does not require a Hortator restart or install the
bundled clock package into its environment.

When agents work concurrently, agree on branch/file ownership and one integration
owner. A separate branch name in a shared checkout does not isolate edits; use
agreed isolated checkouts for independent writers or keep their paths disjoint
without checkout changes. Shared-runtime operations and publication still follow
AGENTS and the PR procedure above.

### Existing capabilities

Enable the optional researcher through **Plugins → Sub-agent researcher · experimental**,
select its dedicated research profile, and grant it under **Bots → Capabilities**.
Use **Bots → Control → Background jobs** or the plugin editor to inspect assignments,
saved reports, timing/token evidence and cancellation. Read or claim finished jobs
to release pending-notification capacity. No existing bot grants or model settings
change merely by installing the feature.

[RESEARCH_ASSISTANT.md](RESEARCH_ASSISTANT.md) is authoritative for all researcher
defaults, search limits, capacity, task batches, provider credentials, prompt tuning
and request examples. [BACKGROUND_JOBS.md](BACKGROUND_JOBS.md) defines dispatch,
completion notifications, deadlines, retention, shutdown and recovery.

## Prompt controls and a fresh conversation

Use **Prompt library** to edit generated instruction/input wrappers and their system/user role. Use **Bots → bot → Prompts** to enable layers or choose a placement-specific template override. Existing settings stay enabled until changed. **Bots → bot → Control → Forget everything before now** cancels the target's active work, clears its summary and hides earlier messages, including delayed history. Type the stable bot ID and confirm. Memories survive; other bots are untouched. See [PROMPTS.md](PROMPTS.md) for minimal-context setup, placeholders, cutoff semantics and snapshot compatibility.

**Prompt library → Image context guidance** is the shared image wording. The
2026-09-19 revision distinguishes unavailable current images from earlier written
observations and discourages routine disclaimers. Source defaults seed new
installations only; updating an existing installation requires saving this prompt
through the dashboard/control API. Existing layer switches and overrides remain
authoritative. This change does not require editing memories or resetting context.

For [shared compaction and recall](PROMPTS.md#shared-compaction-and-recall),
edit the saved `runtime-compaction-instructions`,
`runtime-compaction-instructions-conversation` and `runtime-summary` records in
**Prompt library**. The first two retain their format-specific instructions.
Seeding fills missing records only for these three templates. Compare saved
wording before editing, preserve owner customizations and use an idle window
because configuration saves can cancel affected work. Verify the selected
templates under **Bots → Prompts** and check **Trajectory** on subsequent turns.
No context reset or forced compaction is needed.

## Dashboard workbench

Configuration lists and entity dropdowns default to **name A–Z**, ignoring case:
all `LOKI - …` profiles stay together even when their IDs or creation order differ.
Numbers sort naturally (`LOKI 2` before `LOKI 10`); equal names use stable IDs as a
tie breaker. Quick Open and prompt choices use the same rule. Select/Default/All
options remain pinned. Column headings still switch table sorting; a fresh
inventory opens with Name ascending. Refreshing keeps the selected record and
unsaved editor fields. Events, turns and snapshot history keep chronological order.

In **Bots**, **Trigger** beside Start/Pause requests one turn immediately using the
bot's current context, prompts, model and tools. It skips the wake timer, the
new-message/idle gate and personal send cooldown; configured silence remains an
available decision. A paused bot temporarily connects, waits up to 30 seconds for
Discord/history readiness before inference, runs once and stays paused. A running
bot returns to its configured cadence after that turn. Timer `0` remains off.
Saved configuration and revisions are not changed. The usual room spacing,
global/provider pause, provider recovery waits, concurrency and usage limits apply.

An untargeted Trigger selects the allowed conversation with the most recent
non-deleted human activity after the bot’s context reset. It uses message time,
not history-import order or recent bot replies. Human activity directed to another
participant still counts for choosing a conversation; it does not grant this bot
that participant’s mention/reply activation. Hortator still requires owner activity. An explicit API
channel target takes precedence. Without eligible human activity, the untargeted
request fails clearly; it does not fall back to old bot-only threads. Ordinary
scheduling retains its pending-input/oldest-evaluated fairness rule. No fake message or new prompt is inserted. Busy clicks are
refused rather than queued. The button is disabled during a turn; **Pause** can
cancel even a trial of an already-paused bot. Trajectory records `manual_trigger`.
Failed trials of paused or timer-off bots do not start autonomous recovery turns;
configured provider-request retries still apply within the one turn.

Open **`http://127.0.0.1:8000/`** for the active desktop workbench. Inventories are compact lists; click column headings to sort, a record name to edit, or a bot's model/provider/context link to inspect the related record. Editors dock beside the inventory and have a **Maximize editor** control for long JSON, prompts and evidence. Settings still save through the existing API with revision checks; credential fields have their own write-only save buttons.

| Key | Workbench action |
| --- | --- |
| `Ctrl-K` | Search and open a page or configuration record |
| `Ctrl-B` | Collapse/expand the navigation sidebar |
| `Ctrl-S` | Save the active configuration editor |
| `/` | Focus the inventory filter when not typing in another field |
| `Escape` | Close Quick Open, or close the focused editor with draft protection |

Navigation protects unsaved configuration, invalid JSON, note edits and pending credentials. Confirming discard does not undo a request already submitted to the API. Polling does not overwrite the open draft, and an older save completion must not close a newer editor. The source/commit/build details remain visible independently of whether the selected record is being edited. Trajectory and Analytics retain their existing diagnostic workflows in the active frontend.

Use the **Legacy dashboard** link or **`http://127.0.0.1:8000/legacy/`** for the frozen previous UI while comparing workflows. Both entry points use the same session, API and live configuration; switching dashboards is not a data restore and opening both does not start a second council process. Owner acceptance of the replacement is pending. No new functionality is maintained in the legacy frontend.

The existing **`npm run build --prefix web`** builds both entry points into `web/dist`; the installed refresh/deployment workflow needs no additional build command. Commit before the final build/restart so both dashboard stamps match the intended server commit. The fallback's source, tests and build input are isolated and can later be removed without backend or database work; see [DASHBOARD.md](DASHBOARD.md#ownership-and-removal-boundary). Actual test and deployment evidence belongs in [VERIFICATION.md](VERIFICATION.md).

## Process and storage

Use **one Uvicorn worker per data directory**. A file lock prevents two council runtimes from claiming the same database. Do not start a second bot runner, use `--reload` in production, or put multiple replicas in front of one SQLite file. Every Discord application has its own supervised client task within the one Python event loop. A failing client's connection does not take down the others.

This workspace sets `HORTATOR_DATA_DIR=/home/codexy/.local/share/hortator`, outside the Git checkout. The installed `/home/codexy/.local/bin/hortator` launcher loads `/home/codexy/.config/hortator/runtime.env`, changes to the application root, and runs `uv run hortator` with your arguments. Both files live outside Git and remain available when switching branches. The underlying CLI still falls back to `./data` if no directory is supplied, so use the launcher or source the external environment file before running the CLI directly. Storage includes:

- `council.sqlite3` plus WAL files: configuration, observed messages, context checkpoints, scoped memory, requests, turns, events, encrypted secrets, auth sessions and outbox.
- `master.key`: Fernet encryption key, unless supplied through `HORTATOR_MASTER_KEY`.
- `initial-password`: one-time bootstrap password, created only if no password is configured.
- `artifacts/`: bot/turn-owned generated media.
- `audio/`: private original audio cache for the opt-in [Audio input](AUDIO_INPUT.md) capability. Include it in backups; signed Discord links can expire.
- `images/`: private image cache used by the shared multimodal pipeline; originals within the intake limits, disclosed replacements for JPEGs resized from above 64 MP. See [VISION.md](VISION.md).
- `sites/`: owned document drafts, immutable publication blobs and local revision data; queue metadata lives in SQLite.
- `site_history/`: separate private Git snapshots of complete sites selected for remote delivery, with job/revision metadata; no source-code submodule or credentials.
- `workspaces/`: private bot/channel/task files and generations.
- `filesystems/`: one saved directory per bot for the opt-in [Simple filesystem](FILESYSTEM.md), retained while unmounted.
- `jobs/`: isolated execution metadata and retained stdout/stderr logs; `jobs/archive/` keeps automatically archived metadata by original job ID.
- `fetched_documents/`: complete private text snapshots with stable reading offsets.
- `ssh/`: public SSH key exports and verified host pins in `known_hosts`. Private SSH keys stay encrypted inside the database, never as plaintext files here.
- `logs/`: private operational and rollout evidence, captured separately in complete operator archives.

The data directory is mode 0700; database/key/artifacts are owner-readable. **The master key is required to recover credentials.** Protect the key separately from the database and restrict host access. Conversations, prompt snapshots and provider response content are intentionally stored as readable observability data; secret encryption is not full-disk encryption. Never commit the data directory.

The application retains history instead of silently discarding observability. Monitor available disk space; back up and offload on the owner's explicit request using the [backup procedure](#backup-and-restore). Large contexts and many bots increase CPU, memory, database and provider usage; tune concurrency and cadence for the host. SQLite is appropriate for this single-host design; this implementation does not claim a horizontally distributed scheduler.

Dashboard reporting uses a bounded read worker and summary polling; see
[reporting ownership and migration](CONCURRENCY.md#reporting-reads) and
[full evidence retrieval](API.md#reporting-summaries). The writer, bot state and
Discord clients retain one runtime owner. Startup may take longer once when
backfilling reporting metadata for an older database.

## Shared shell guidance monitoring

The 2026-11-08 shared [shell call convention](PROMPTS.md#shared-shell-call-convention)
applies to every bot/provider whose actual request advertises shell. It does not
change grants, validation, provider settings or cache accounting. Existing prompt
library controls remain the operator's way to edit/disable guidance; no new trial
switch is needed. A code deployment seeds its default record once. Request
`context.prompt_layers` records the selected template, revision and content hash.

Use the existing external request ledger for a bounded before/after report:

```bash
uv run python scripts/report_shell_calls.py \
  --database /home/codexy/.local/share/hortator/council.sqlite3 \
  --since 2026-11-08T00:00:00+01:00 --until 2026-11-09T00:00:00+01:00
```

Choose actual observation boundaries; the example is not a scheduled job. The
script opens SQLite read-only, never opens the vault, never contacts a provider
and emits aggregate metrics without prompt text or tool commands. It groups by
bot, provider, profile, requested model, convention content hash and role (or absent).
Use separate time windows for pre-rollout and later disabled/empty guidance;
both have the absent key. Malformed stored envelopes are skipped with explicit
`ledger_diagnostics` counts; classifier/evaluator errors still abort the report.
Diagnostics cover the whole scanned generation window, not only shell cohorts:
scanned rows equal grouped attempts plus skipped rows plus `rows_without_shell`.
Tool-shape validation precedes eligibility, so a malformed tool envelope has
unknown eligibility; context/response validation applies only to shell rows.
Each transport retry remains a separate attempt. Complete responses require
`stop`/`tool_calls`; incomplete/error attempts are separate. Report omission-bearing
responses over complete responses and missing-operation calls over nonempty shell
objects, alongside malformed arguments, help/no-tool outcomes and shell uptake.
Schema-valid actions are not proof of successful execution or useful work.

Cache/input/TTFT metrics use **all eligible attempts** with reported measurements,
including failures; their `attempt_` field names make that basis explicit.
`attempt_finish_reasons` reports every boundary, including missing/nonstandard
reasons, so exclusions from omission denominators are visible. Cache counts come
from normalized provider-reported fields already in the ledger.
Missing/inconsistent counts remain unknown; a reported zero is a real zero.
Compare reported sample counts, minimum/median cached share, total uncached tokens,
input size and TTFT. Do not use medians alone to hide cold samples or compare raw
percentages across substantially different context sizes, compaction, task mix,
provider routing or idle intervals. A changed requested slug is a separate cohort;
reported backend identity can be inspected in the existing response evidence.

At deployment, retain the exact startup time/head and a pre-deployment report in
ignored audit storage. Recheck ordinary traffic after eligible requests arrive;
if no relevant traffic has arrived, report insufficient evidence. Inspect sample
trajectories for task relevance, redundant shell use, ignored instructions,
example copying and existing Engram missed-update counts alongside the report.
This is ongoing operational observation,
not another paid replay or a claim that live effectiveness is already established.
Use the common template for a measured correction if needed; do not introduce
vendor-specific fallbacks or silently relax the original schema.

## Verification scratch and cleanup

Before a full gate, check space with `df -h /tmp` and inspect this task's scratch
usage. A shared tmpfs can fill even when the repository disk has room. Pytest's
project configuration uses `tmp_path_retention_policy = "failed"`: successful
`tmp_path` fixtures are removed on teardown, while failed fixtures remain under
pytest's normal retention rules. This changes no assertions or test selection.
Some isolated agentic fixtures deliberately require `/tmp/` or `/private/tmp/`;
moving `TMPDIR` elsewhere is not a substitute for respecting that safety guard.

At task completion, clean the temporary resources created by this project:

- Preserve useful logs, failed-check evidence and diagnostics under the ignored
  dated `audit/` folder or external data storage before deleting their originals.
- Inspect process command lines, working directories and open files. Do not
  delete active test directories, runtime files, Screen sockets or another
  agent/application's scratch. A matching filename alone is insufficient proof.
- Remove confirmed inactive `hortator-e2e-*` fixtures and temporary generated
  dashboard builds. Check the test server has stopped first; these fixtures are
  separate from the persistent data directory. Never delete a Git worktree as
  scratch without the repository's worktree/unmerged-work checks.
- Record what was removed, where evidence was archived and any unresolved space
  problem. Avoid blanket `/tmp` deletion and recurring system-wide cleanup jobs.

The owner requested this workflow on 2026-09-28 after a full local gate exhausted
the shared `/tmp` filesystem. Durable runtime data remains outside temporary
storage at the location documented above.

On 2026-10-01 the owner approved one specific retention cleanup: the 29 manual
backup/dashboard snapshot directories dated before 2026-09-17 in the ignored
`audit/2026-10-01/03-disk-usage/two-week-retention-proposal.json` inventory, after
preserving a fresh verified recovery point. September 17 and newer copies stay.
These are independent full copies, not an incremental chain. This approval is
not an automatic recurring deletion policy; completion evidence belongs in the
ignored audit record. Inspect the current `.latest-requested` pointer before
removal and update it to the freshly verified requested backup, not a guessed
historical path. Durable live message/request/image/site history is outside this
cleanup scope.

## Branch changes and persistent storage

Keep the database, encryption key, bootstrap password, artifacts, and logs in the external data directory. Some historical branches tracked `data/`; moving between those commits can replace or remove files inside the checkout even though the current branch ignores them. Never restore those historical files over the external live directory.

Follow the [single-restart procedure](#publication-and-local-development-deployment). An identical-tree branch preparation or squash merge does not need a stop, rebuild or reload. When changing checkout-loaded code or deploying a different source tree, stop the foreground server with Ctrl-C in Screen, prepare the intended task branch, and leave the runtime stopped until the finished change is published and checked. Then rebuild `web/dist` for the selected commit and start through the external launcher. The launcher selects the same external database on every branch. Code, dependencies, and generated UI remain in the checkout.

Separating storage from Git does not make schema changes reversible. Follow the owner's [on-request backup policy](#backup-and-restore), including for branches with schema changes; do not create a backup implicitly for each deployment. Use an explicit `--data-dir` pointing to separate temporary storage for tests or experiments that should not use live configuration.

### Repeating the squash-merge workflow

The default next-task path verifies the merged PR and identical running, checkout and fetched-main trees, then creates the fresh task branch directly from `origin/main` without restarting; see [publication and local development deployment](#publication-and-local-development-deployment). The following helper is an **optional full stop/build/start**, for an intentional reload or branch transition that needs one. It is not an automatic step after every merge. From a normal shell prompt:

```bash
hortator-next-feature
```

The user intentionally uses `feat/next_feature` as a local placeholder and renames it before pushing. This command checks the canonical repository and clean tree, fetches main, verifies that the current task and any existing placeholder are merged, and verifies the shared Screen foreground process before sending Ctrl-C. Squash merges are accepted only when GitHub CLI reports a merged PR whose exact head matches the local tip and whose merge commit is included in fetched main. Extra local commits, divergent main, another worktree owning main/the placeholder, failed merge verification, unrelated foreground commands and concurrent maintenance stop the operation. No automatic stash, reset, rebase, merge commit, branch deletion or push occurs.

The worker runs inside the existing Screen Bash and preserves attachments, startup/profile settings, scrollback and colors. It performs `git switch main`, `git pull --ff-only origin main`, prepares `feat/next_feature`, runs `uv sync --frozen`, `npm ci --prefix web`, `npm run build --prefix web`, then starts the existing external runtime launcher with `--color`. An existing placeholder at the selected main commit is reused. An older verified-merged placeholder is retained under a unique `archive/next_feature-<UTC>-<old-commit>` name before a fresh placeholder is created; named task branches remain untouched. The worker runs a temporary private copy outside the checkout so a branch switch cannot remove the running workflow.

The invoking terminal reports progress and verifies the public dashboard build stamp against the startup-captured `runtime.started` record and HTTP health without reading a dashboard password. A successful external invocation records non-secret deployment evidence in `$HORTATOR_DATA_DIR/logs/next-feature.json`. Build output and failures are visible in Screen. Refresh the browser with **Ctrl-Shift-R** after completion. The command does not attach/detach viewers automatically; `screen -x hortator` joins the existing display.

Two additional modes are available:

```bash
hortator-next-feature --check    # Fetch/check prerequisites; no stop, checkout or build
hortator-next-feature --refresh  # Build/restart the clean current task; no fetch or branch switch
```

`--refresh` is useful after committing and publishing a feature in an open PR, once appropriate local checks pass; remote CI/reviews may still be running. Before touching Screen, the helper verifies an open same-repository PR at the exact local branch/head, targeting `main` or belonging to a registered native stack rooted there. Missing, stale or closed publication is refused. An empty `feat/next_feature` equal to the known `origin/main` needs no new PR. The helper does not itself publish or establish review readiness; satisfy the [publication workflow](#publication-and-local-development-deployment) before deploying a completed change. Invoke from a shell prompt: text typed into the active runtime console is not a shell command. If invoked at the shared Screen's own idle Bash prompt, the workflow runs there directly and hands the terminal to the server. Missing Screen sessions are reported, not recreated automatically; follow the shared-terminal recovery procedure below if needed.

During the explicitly authorized recovery stack, GitHub can restack remote heads after a lower squash merge. A preserved original local head is then deliberately insufficient proof for `--refresh` or the next-task merge check. Keep that original ref, fetch and inspect the current remote head and merge evidence, and prepare a new local task ref at the verified remote head if needed. Stop Screen before changing the working checkout; do not reset/rebase the preserved original history or bypass the publication check.

Preflight failures leave the runtime running. After shutdown, a failed dependency/build/startup step leaves an explicit failure in Screen and does not start a partially built release. Inspect the error, fix its cause and retry (use `--refresh` if the branch transition already completed). Runtime shutdown uses the existing cancellation rules. This command does not create a configuration backup or change bot/provider settings. Backups follow the owner's [on-request policy](#backup-and-restore).

The tracked shell entry point is `scripts/hortator-next-feature`, with its standard-library controller in `scripts/next_feature.py`. The workspace installation is a symlink in the user's existing PATH:

```bash
ln -s /home/codexy/codex/astra-council_cabinet/scripts/hortator-next-feature \
  /home/codexy/.local/bin/hortator-next-feature
```

Installation does not alter `.bashrc`, `.profile`, `.screenrc`, the runtime launcher or credentials. It requires the existing runtime environment/launcher plus Git, GNU Screen, Python 3.14, uv, npm and `ss`; GitHub CLI authentication is needed for squash-merge verification when ordinary ancestry cannot prove inclusion. This launcher is local operator automation, not a bot tool.

For a manual branch transition that requires stopping, attach with `screen -x hortator`, let active work finish, then press Ctrl-C and wait for the shared Bash prompt. This begins the task's one planned stop/start cycle; do not start an intermediate unchanged build. Use a new task name when the placeholder already exists:

```bash
cd /home/codexy/codex/astra-council_cabinet
git status --short
test -z "$(git status --porcelain)" &&
git switch main &&
git pull --ff-only origin main &&
git switch -c feat/next_feature
```

The clean-tree guard stops if edits remain; commit them on their task branch or resolve them deliberately. `--ff-only` refuses divergent history instead of creating a merge commit. Do not work on main if the pull or new branch creation fails. A squash merge has a new commit ID, so do not merge the old feature branch back into main or rebase it automatically. Keep old local branches until their work is verified as merged; delete them only when requested. [Git pull documentation](https://git-scm.com/docs/git-pull).

Keep the outage limited to work that requires the shared checkout/runtime to be stopped. Prepare independent checks before shutdown where possible. Once appropriate local checks pass and the change is committed and published in its PR, build and start the foreground server; do not leave it stopped merely while broad CI or independent reviews run. Use isolated source for concurrent verification when needed. If a later correction changes loaded application code, evaluate that correction explicitly; a test/documentation-only commit or a squash merge of identical application code does not require another restart.

When ready for the planned deployment, restore dependencies if needed, build the dashboard and start the foreground server:

```bash
uv sync --frozen &&
npm ci --prefix web &&
npm run build --prefix web &&
/home/codexy/.local/bin/hortator serve --host 127.0.0.1 --port 8000 --color
```

When the feature is finished and locally verified, commit it on its task branch, push and open its PR targeting `main` **before** the final build/restart. Builds embed commit metadata, so a build produced before that commit correctly identifies the older commit plus uncommitted changes. Start the independent technical council and [PR triage](#independent-pr-review-and-check-monitoring) with the parent-owned T3 watch. Local development deployment may proceed while they run. Publication and GitHub squash merging after council review and required checks have standing owner authorization. Complete and verify the merge.

## Running code identity

Send **`!version`** or **`!ver`** to Hortator, or inspect the dashboard's **Running server** banner. Both show the commit, commit title and ISO 8601 commit date/time in UTC. The command also shows startup time, branch, source cleanliness and package version. These are deterministic commands and remain available while model execution is paused. The authenticated **`GET /api/version`** returns the same server metadata; `/api/status` includes it as `version`. Hortator can query `council_inspect` with `resource: "version"` when answering an owner question.

Server metadata is captured once at startup and is not recomputed on each request. A later Git checkout does not change the identity of loaded code. The dashboard embeds a separate source stamp and build timestamp during Vite's build; **Build details** shows both identities and highlights differing commits. Uncommitted builds remain explicitly labelled, even when commit IDs match; the commit alone cannot identify their local edits. The package's `0.1.0` remains compatibility metadata, not the displayed release identity. `/api/health` keeps its small existing package-version response; detailed metadata requires dashboard authentication.

Git-free archives report unavailable commit metadata unless supplied with an explicit build stamp. Docker carries the dashboard stamp into the Python package. To build a stamped image from a committed checkout:

```bash
docker compose build --build-arg HORTATOR_BUILD_INFO="$(uv run python -m hortator.version)"
```

This argument is non-secret source metadata (commit, commit title, timestamp, branch and dirty flag), not credentials. A packaged Python deployment can use the same `HORTATOR_BUILD_INFO` JSON or `hortator/_build_info.json`; Git metadata takes precedence in a real checkout. No version stamp contains a database path or runtime secrets. Build output/stamps remain ignored by Git.

## Shared GNU Screen terminal

The workspace runtime runs in the named GNU Screen session **`hortator`**, window **`dashboard`**, under the `codexy` account. Use this session for runtime commands so the operator and agent share the same terminal and output. The shell remains available after stopping the server. Screen survives terminal disconnection; it does not restart the machine or automatically restart a crashed application.

For a repeatable harness fast action, run **`/home/codexy/.local/bin/hortator-start`**. Install that command as a symlink to `scripts/hortator-start`. It loads the existing runtime environment, creates a missing Screen using the user's `.screenrc` and login/interactive Bash, or starts the server in the existing idle repository shell. An already-running shared server is left alone. It refuses unrelated foreground work or an occupied port outside that session, preserves attachments and checks API health. It does not switch branches, rebuild, restart a running server or attach the caller. After changing code, use the existing build/refresh workflow instead. To start and then join from an interactive terminal, use `hortator-start && screen -x hortator`.

Attach, including when another terminal is already attached:

```bash
screen -x hortator
```

Press **Ctrl-A, then D** to detach and leave the dashboard running. Press **Ctrl-C** to stop the foreground server and return to the shared shell. From that shell, restart with:

```bash
hortator serve --host 127.0.0.1 --port 8000 --color
```

The server serves both the built dashboard and API at `http://127.0.0.1:8000`. To access it from a different computer, forward that port over SSH or use the configured reverse proxy. The shared shell and Screen's default directory are `/home/codexy/codex/astra-council_cabinet`.

Terminal output is saved to `/home/codexy/.local/share/hortator/logs/hortator.screen.log`, with a one-second flush interval. The user's `/home/codexy/.screenrc` sets 50,000 lines of Screen scrollback and `termcapinfo xterm* ti@:te@` for terminal scrollback. Keep that configuration. Screen's own history is available with **Ctrl-A, then [**, followed by arrows/Page Up/Page Down; **Esc** exits copy mode. Mouse-wheel/terminal history behavior also depends on the attaching terminal. Inspect runtime output without taking control (logs are private and must not be pasted without redaction):

```bash
tail -F /home/codexy/.local/share/hortator/logs/hortator.screen.log
screen -ls
```

`screen -ls` shows the current session identifier and socket directory. On this host the socket is `/run/screen/S-codexy/<pid>.hortator`; its PID changes when a new Screen session is created. The stable attach name is `hortator`.

After a reboot, if the session no longer exists, recreate it from the repository root:

```bash
cd /home/codexy/codex/astra-council_cabinet
source /home/codexy/.config/hortator/runtime.env
mkdir -p "$HORTATOR_DATA_DIR/logs"
chmod 700 "$HORTATOR_DATA_DIR/logs"
umask 077
screen -c /home/codexy/.screenrc -dmS hortator -t dashboard -L -Logfile "$HORTATOR_DATA_DIR/logs/hortator.screen.log" bash --login -i
screen -S hortator -p dashboard -X logfile flush 1
screen -S hortator -p dashboard -X stuff $'/home/codexy/.local/bin/hortator serve --host 127.0.0.1 --port 8000 --color\n'
```

An interactive login Bash reads this user's `.profile`, which sources `.bashrc` (the file is `.bashrc`, not `.bash_rc`). This loads their aliases and PS1. Do not use `--noprofile`, `--norc`, or an empty Screen configuration. The recovery on 2026-09-07 verified the login/interactive flags, nonempty prompt, and `ll` alias. Preserve an existing attachment when restarting the foreground server; recreating Screen is only necessary if the session is gone.

The agent can send commands through `screen -S hortator -p dashboard -X stuff` and inspect the same output log. Inspect the foreground process first, then use Ctrl-C to stop this server and wait for Bash to regain the terminal before entering a shell command. The CLI now closes dashboard SSE streams before draining HTTP connections, so an open dashboard does not hold shutdown indefinitely. Other HTTP requests have a ten-second drain backstop; runtime cleanup then cancels model/tool work using the existing delivery rules. Confirm process exit before startup or backup. Older branches lack this SSE fix and can require a second Ctrl-C after confirming no active work. Avoid `screen -Q` queries on this host: a session disappeared during a query and the cause is unconfirmed. Use `screen -ls`, `/proc` and the log. Screen may expand variables in `stuff`; source a local script for shell diagnostics involving `$PS1` or other shell variables. Do not start a second council runtime outside this session.

## Console inspection and filtering

Argument-validation warnings now show the reported schema path and rule directly
(for example `$.length [type]: Expected integer.`), with an error count and execution
flag. The summary shows up to three rule/schema explanations without quoting
rejected values. Rule-less errors identify the field and direct you to evidence.
Required/unexpected-field errors may report the root path; stored evidence names
the specific fields. JSON syntax and batch refusals retain their existing specific
top-level cause, including budget/configuration refusals.
`f` shows cached JSON
details, which may be a preview; use `T` twice for stored evidence (then `n`/`N`
to page) or inspect the ledger for complete feedback and usage. See the
[console evidence contract](HTTP_EVIDENCE.md#console-contract).

For private inspection from Discord, enable **Plugins → Reasoning viewer** and
the desired bot's **Capabilities → Reasoning viewer**. New answers with readable
captured reasoning receive a button; only the configured human owner can open
its private paged viewer or download. The final generating request is selected
first; earlier requests remain separate. Disabling the grant blocks existing
buttons without deleting evidence. No provider calls are made and the footer is
unchanged. See [Reasoning viewer](REASONING_VIEWER.md).

Timestamps use **bold soft blue** (ANSI 256-color 110), without a background block,
for contrast on gray and black terminals. The owner rejected the interim white
timestamps because they blended with body text (2026-09-15). Event scopes,
severities and field labels are bold; labels use a muted teal and numeric values
warm amber. Model/profile values are blue and URLs light cyan. Existing bot,
provider and scope colors remain distinct. This applies to events, replays and
console notices; plain `--no-color` text and field ordering are unchanged.

The foreground `hortator serve` console receives the same redacted operational events persisted in SQLite, plus Python/Uvicorn warnings and errors. Lines include a local ISO 8601 timestamp with UTC offset, severity, scope, event kind/sequence and bot/provider identity when available. Request/turn details retain IDs for correlation with dashboard trajectories. The default is **INFO, all scopes enabled, details folded**. Healthy dashboard GETs are DEBUG; normal bot turns, provider requests, tools, compaction, deliveries and gateway changes remain visible. HTTP 4xx/5xx responses are warnings/errors. Console filters never change scheduling, grants, configuration, Discord notifications or event persistence.

Memory mutations emit **`global_memory.changed`** or **`memory.changed`** in the
context scope. The console appends **`units_affected`**, then **`unit_total`**, after
existing fields and before any message. Units are stored Unicode characters,
matching quota accounting (not tokens, UTF-8 bytes or key lengths). A write,
including replacing/editing a note, counts the full saved replacement; a deletion
counts the removed note's length. This measures the payload handled, not net
growth or a character diff. Deleting a missing key reports zero. Counts reflect
credential-redacted stored text. `unit_total` is the post-operation global notebook
total for that bot, or the affected bot/channel total for private memory. Expanded
evidence also records `unit: "characters"`, scope and existing budget fields.

For example: `operation=delete · units_affected=3393 · unit_total=39299`.
Successful over-budget changes include the same counts in their budget warning.
Model and owner edits share this accounting; reads, usage discovery and rejected
writes do not emit successful memory-change events or invent affected counts.

Every `request.completed` line appends **`reasoning_tokens`, `total_tokens`, `tps`** after the existing fields, including `finish_reason`. This covers individual tool-call responses, final answers and compaction; counts are never accumulated across rounds. Completion lines are not clipped by the ordinary console preview limit. Existing field order, TTFT and message-last formatting remain intact. For example, a suffix can read `finish_reason=tool_calls · reasoning_tokens=1200 · total_tokens=206240 · tps=179.6`.

`output_tokens` is still the provider-reported completion count, which includes reasoning; `total_tokens` includes input plus completion once. The new diagnostic counts prefer reported usage, otherwise reuse the fixed `cl100k_base` text estimates described under [footers](#discord-message-footers), marked **`~`**. Missing reasoning is **`none`**, while **`0`** requires an explicit upstream zero. Streaming TPS is completion tokens divided by seconds from the first token to the end of the request, displayed with one decimal; a missing completion count uses the marked text estimate. Buffered responses or unavailable timing show **`tps=none`**. Raw counts/billing remain unchanged; event `token_counts` and `tps_source` retain numeric provenance for dashboard inspection. Reasoning text remains private. The Discord footer and its final-request-only timing/count behavior are unchanged.

In the attached Screen window, press a key without Enter:

Scope colors are consistent across events and help: system white, bots magenta, providers cyan, Discord blue, tools yellow, context green, dashboard teal. Shortcut keys stand out in bold yellow. Enabled/online states are green, disabled/error states red, and offline/idle values and long profile IDs muted. Bot/provider identities are highlighted; warning/error messages use their severity color. Expanded JSON also colors numbers, booleans and nulls. All text labels remain present in plain output and with `NO_COLOR`.

| Key | Effect |
| --- | --- |
| `+` / `-` | Increase/decrease verbosity: ERROR → WARNING → INFO → DEBUG |
| `f` | Fold/expand JSON and exception details; redisplay the last five matching entries |
| `T` / `P` | Independently cycle tools/providers through concise → event JSON → stored evidence, replaying the latest matching entry |
| `[` / `]` | Select an older/newer retained event in the selected tools/providers scope |
| `n` / `N` | Next/previous page of the selected stored evidence snapshot |
| `r` | Replay the last 20 matching entries with their original timestamps |
| `e` | Replay recent warnings/errors, using a separate 50-entry history so polling cannot displace them |
| `i` | Read-only snapshot: council enablement, bot enablement/gateway/profile/active turn, provider enablement/failure count/circuit delay |
| `d` | Toggle Discord, received-message and delivery events |
| `p` or `a` | Toggle providers and model requests |
| `w` | Toggle web/dashboard HTTP traffic; successful requests also require DEBUG (`+`) |
| `b` / `t` / `c` / `s` | Toggle bots/turns, tools, context/compaction, or system events |
| `0` | Restore INFO, all scopes, folded details |
| `?` or `h` | Show the current filters and key map |

Every filter change prints its state. Disabled scopes hide their warnings/errors too; `0` restores visibility. `i` is an explicit snapshot independent of filters. Keys do not stop or reconfigure bots. Ctrl-C still stops the foreground server; Ctrl-A then D still detaches a Screen viewer. Normal terminal scrollback remains available: there is no alternate screen, cursor repaint or screen clearing. `f` affects subsequent output and appends a short replay; it does not rewrite old scrollback.

For a terse `job.failed` line, press **`T` twice** from the default view, then use **`[` / `]`** to select the incident and **`n`** to read more. Stored evidence joins the original tool arguments and command, job state, exit code, stdout/stderr and retained tool result. A nonzero command exit with successful workspace copyback is labeled **`command_exit`**; runner/validation errors are identified separately. A command exit is still recorded as a failed job, but its output lets the operator decide whether that result was expected. Missing or expired evidence is stated explicitly, never reconstructed by rerunning the command.

Use **`P` twice** for a provider request's recorded request body, response, context, usage, timings and error. Select a `request.*` event when a provider health event has no request ID. This reads the existing trajectory, not HTTP wire logs. Tools/providers detail levels are independent of each other and of the lowercase scope switches. Document and publishing events belong to the tools scope. The ordinary concise view stays available by cycling again or pressing `0`.

Evidence pages contain at most 6,000 characters or 80 source lines. Navigation pins the selected snapshot; new live events cannot steal the reading cursor. A snapshot is bounded to 8,388,608 Unicode characters (individual job-log reads cap at 8 MiB), with explicit event/request/job/result IDs for further dashboard inspection if it reaches that limit. Full stored commands and output are available beyond the short event preview; credentials remain redacted at every detail level. The private provider evidence section includes returned reasoning captured since the reply-protocol hotfix; older discarded reasoning remains unavailable. Secret redaction is applied again before each page is displayed. The global `f` switch can also expand event JSON while the independent tools/providers depth remains selected.

The first occurrence of an incident is immediate. Identical errors/gateway transitions and repeated HTTP requests are grouped over 30 seconds, with a count and latest event reference. Different errors or bot/provider identities are separate groups. All operational occurrences remain in SQLite. The console keeps 200 recent entries plus 50 warnings/errors and loads bounded recent ledger history at startup for replay without automatic chatty backfill. Details are bounded and explicitly indicate truncation; use the event ledger/trajectory for the full stored record.

Console preferences last for this server process. Startup options also work with redirected output or noninteractive service/container logs:

```bash
hortator serve --host 127.0.0.1 --port 8000 \
  --console-level debug --console-scopes providers,bots,tools \
  --console-details --no-console-keys --no-color
```

Available scopes are `system,bots,providers,discord,tools,context,dashboard`, or `all`. Colors automatically turn off for redirected output, `TERM=dumb`, or `NO_COLOR`. Single-key input is only enabled on a foreground terminal with a terminal output stream; `--no-console-keys` leaves terminal input untouched. Terminal echo/canonical input are restored on orderly SIGINT/SIGTERM shutdown. Do not use SIGKILL for normal runtime control.

**This shared workspace inherits `NO_COLOR`.** The user explicitly wants colors in Screen, so append **`--color`** to its foreground serve command to override automatic detection and `NO_COLOR`. Do not unset the shell environment globally. `--color` and `--no-color` are mutually exclusive; without either flag, the normal automatic behavior above applies. Older branches may not support this new flag.

Exact known credential values and structured secret fields (including `authorization`) are scrubbed. The owner removed the speculative `Bearer`-word regex on 2026-10-07 from shared text handling, the console and the private reasoning viewer after it corrupted ordinary prose. The console retains a separate keyword-assignment regex, described below; it can still mask literal authorization-header examples. This does not change credential isolation or the structured-field policy; see [the owner’s decision](DOCUMENTS.md#owner-decision-on-publication-filters--2026-09-30). Ordinary event output still omits vendor reasoning; explicit private `P` evidence can show retained provider reasoning and partial failed streams. HTTP access logs omit query strings, headers, cookies and bodies. Explicit provider evidence inspection can display the redacted request/response bodies already retained in the trajectory. Untrusted terminal controls are escaped. Low-level Discord/HTTP transport wire-debug payloads remain disabled even at console DEBUG; safe runtime events provide the inspection data. The Screen logfile records what was displayed; it is not an unfiltered substitute for SQLite. Discord incident notifications retain their existing independent dashboard setting and throttling. A richer dashboard log panel is deferred.

### Text filtering inventory · 2026-10-07

The owner requested this inventory alongside removal of all three copies of the
`Bearer`-next-word heuristic. The other rules below remain unchanged; listing
inherited behavior does not establish owner approval or authorize new filters.

| Rule | Scope and effect |
| --- | --- |
| Exact saved-secret replacement | `Vault.redact` replaces literal vault values of at least six characters with `[REDACTED]`, excluding public Discord `/user_id` values. Shared callers include incoming/stored messages, outgoing answers, tool results, memories, UTF-8 document/workspace writes and diagnostics. The private reasoning viewer repeats current-value replacement when reading saved captures. It does not infer credentials from token shape. |
| Structured secret fields | Case-insensitive keys `api_key`, `apikey`, `authorization`, `token`, `password`, `secret`, `private_key`, `access_token`, `bot_token`, `x-api-key`, and `x-subscription-token` have their entire values masked in dictionaries passed through the shared redactor. This includes harmless example values. Plain strings containing those words are not dictionaries and do not trigger this rule. |
| Console keyword-assignment heuristic | `console.safe_text` masks the next value after `authorization`, `api_key`/`api-key`/`apikey`, `token`, `password`, `secret`, `cookie` or `csrf` followed by `:` or `=`. It does not verify the value against the vault: `secret: garden` becomes `secret: [REDACTED]`. This changes console rendering/Screen logs, not Discord answers or the stored event payload. Removing the separate Bearer rule does not remove this rule. |
| Header and URL diagnostics | HTTP evidence masks named credential headers plus cookies, CSRF and proxy authorization. The console also masks structured `headers`, cookies and CSRF; strips URL user-info and, outside full-URL views, query strings/fragments. Access logs show the path only. These are diagnostic views, not a website content scanner. |
| Reasoning-tag removal | `strip_reasoning` removes `<think>`, `<thinking>`, `<analysis>` and `<reasoning>` blocks from public/model-facing content and ordinary console views; an unclosed opening tag removes the remaining text. This regex does not exempt code examples, so a literal tagged example can also be removed. Retained private diagnostics are separate. |
| Private Engram boundary | For enabled turns, reserved Engram suffix markers separate private state from the visible answer. Malformed reserved markers can still end visible output. This is protocol parsing; it does not guess that arbitrary prose is private memory. See [ENGRAMS](ENGRAMS.md). |
| Tool-envelope validation | Ordinary answers resembling obsolete tool-wrapped replies receive a bounded repair opportunity; repeated invalid wrappers are withheld. Research reports separately flag unhandled tool markup as incomplete while preserving evidence. This is answer-format validation, not credential detection. |
| Presentation and size limits | Terminal controls are escaped; console collections, binary fields and long previews are bounded. Tool pagination, Discord length handling and mention suppression have their own contracts. These are not token-word redactors. |

No content-based credential tripwire was found in the site sync worker or its
receiver. UTF-8 document writes still use the shared exact-value redactor above;
ownership, path validation, checksums and transfer limits are separate contracts.

### Warning and error diagnosis

Provider `request.failed` summaries lead with purpose, HTTP status and the
received error, followed by model/transport details. Bounded JSON-in-JSON proxy
wrappers are unpacked for display; an empty upstream `param` becomes
`rejected_field=not specified by upstream`. Outgoing reasoning controls are
labelled `requested_reasoning`, not presented as the failure cause or proof they
were honored. Unrelated image/size metadata stays in expanded `f`/`P` evidence;
HTTP 413 and local byte-bound failures retain relevant size measurements in the
concise line. Original structured events and provider JSON remain unchanged.

Completed text accompanying action calls is withheld by default (`narrate`).
Opt one bot into `progress` under **Bots → Capabilities → Response protocol**;
its separate attempt cap defaults to one, and zero withholds all progress.
Best-effort progress precedes the batch without ending the turn or acknowledging
input. Final text-only answers retain metrics, prepared files/panels and Engram
handling; typing continues while work remains. `end_cycle` mode publishes text
only with the terminal tool; its `cycle.draft_retained`, `cycle.finalizing`,
`cycle.notice_*` and per-turn `cycle.ended` events appear under the bots scope,
and withheld narration keeps using `request.progress_withheld` with
`end_cycle_strike`/`end_cycle_finalizing` reasons. See
[the current response protocol](TOOLS.md#normal-and-extended-turns).

Folded warnings/errors allow up to 640 characters, prioritizing operation, channel and explanation before secondary metrics (ordinary INFO remains 320). `notice`/`note`, handler, phase, retry, site, exit and output-finish fields are visible when present. Different channels, operations and publication sites are not combined as one repeating incident. Use `f`, `T` or `P` for retained detail; console filtering and folding never change the event ledger.

- **`Local total request deadline exceeded: 120 seconds`** means Hortator cancelled its own request timer, even if the provider was sending tokens. The number is the saved provider setting. `error_origin=local_deadline`, `timeout_kind=total`, `purpose`, `phase`, elapsed duration and request identity explain which attempt stopped. Change **Providers → Edit → Total request timeout (seconds)** for future requests if more time is intended. This setting applies to generation and compaction, independently of retained-summary tokens. No timeout settings are changed by the logging update, and this failure does not increment shared provider health or open its circuit.
- **HTTP timeouts** name connect, read, write or pool. Read means waiting for response data, not an SSE parsing error; pool means waiting for a local HTTP connection slot and does not count as an upstream outage. Real transport failures and upstream errors retain their existing health behavior. Discovery reports its own 20-second HTTP timeout separately from completion settings.
- **Compaction interruption** is `compaction.cancelled` at WARNING; an actual failed attempt remains ERROR. Both retain the previous checkpoint. Request IDs link provider failures to compaction/turn events and private partial evidence. An interrupted summary is never adopted.
- **Discord typing** identifies its separate local deadline or exception and says the bot turn continues. A failed presence update retries on its existing interval; a stopped typing task is distinguished from that recoverable update. Receive/callback errors retain message/channel or handler identity plus redacted traceback.
- **Jobs, deliveries and publishing** retain infrastructure errors, command exit codes, uncertain Discord acceptance, site/revision/job identity and known retry timing. No inspection reruns commands or assumes a failed transfer means the remote received nothing. Restarted uncertain sends are not automatically replayed.
- **Background loops and resource limits** say whether the next tick/check will retry or an owned background task stopped. Loop-lag diagnostics identify active bots only as correlation, not proof of which task blocked the loop. Empty exception messages remain identifiable by type rather than producing a blank error.

## Scheduling and message semantics

**Leading exclamation marks:** a single command prefix (`!help`, `! stop`,
or bare `!`) stays outside model context. Hortator handles live commands from
its owner in its existing control scope; council bots skip them. Unknown
`!command` names still produce Hortator's command error rather than falling
through to its model. A further `!` in the first whitespace-delimited word
marks ordinary conversation: repeated leading marks (`!!hello`, `!!!!!`)
and wrapped words (`!hello!`, `!hello!,`) retain the original text,
reply/mention targeting and normal scope/activation gates.
An exclamation in a command argument does not change dispatch (`!prompt ada Hello!`
is still a command). Historical prose can be ingested but never receives live
mention/reply priority. This owner-approved punctuation exception (2026-10-06)
preserves the single-prefix namespace for future council commands; it does not
add command execution to council bots.

**Role pings work like direct pings:** a human `@syndicate` wakes each connected,
enabled bot belonging to that role in an already granted room, including bots
with interval `0`. There is no extra dashboard option. Each client's authenticated
`role_mentions` is matched against its own cached self member; other bots' guild
memberships are never scanned. Multiple receiving clients merge their individual
targets into the shared transcript. The trigger remains `human_mention`, with
`via: ["role_mention"]` and matched `role_ids` in addressing evidence (a simultaneous
reply still uses `human_reply`). A direct ping plus role ping does not create two
turns for the same message. Old history and duplicate creates are not reinterpreted
using later membership changes. Missing self-member cache fails closed for role
matching; direct mentions/replies still work. `@everyone`/`@here` do not qualify.
All pause, scope, owner, budget and concurrency gates below still apply.
Discord supplies current-user membership updates without the privileged members
intent; no new permission or member-fetch request is needed. See the
[Discord gateway intent documentation](https://github.com/discord/discord-api-docs/blob/main/developers/events/gateway.mdx).

**Bots → Edit bot → Capabilities → Allow intentional silence** controls the built-in `council_silence` tool independently for each bot, including Hortator. It defaults on for existing records and new bots and needs no key/global plugin switch. Turn it off for conversation/provider stress tests: the schema is removed from every generation round, the runtime asks for a text contribution, and unexpected silence calls receive explicit refusal/usage feedback within the existing budget. Provider failures, empty/reasoning-only completions and exhausted tool budgets remain visible failures. This switch does not accelerate the scheduler or bypass cooldowns, concurrency, scope or usage limits. Saving cancels an affected active turn, like other bot edits. The deterministic owner command also works: `!set bots dirac {"allow_silence":false}`; use `true` to restore it. Saved shared/persona prompts are preserved, with the current operator policy stated explicitly in runtime context.

A bot gets at most one active turn across its rooms. Its interval starts again when the turn settles. Idle evaluation is optional and begins only after there is conversation history. Pending new input is selected before idle contexts; among eligible contexts, the oldest evaluated channel runs first. Hortator requires a new owner question and never generates autonomous chatter.

**Disable the timer without disabling the bot:** set **Bots → Edit bot → Model & rhythm → Activation interval (seconds)** to **0**, or tell Hortator `!interval loki 0` (replace the stable bot ID as needed). The bot remains connected and observes its granted rooms, but ordinary messages, other bots, historical replay and idle evaluation cannot start scheduled model turns. New live human mentions/replies and granted `/prompt` invocations still work within the existing authorization, concurrency, retry and budget gates. Deterministic owner commands and explicit compaction remain available. A failed directed turn is not automatically retried after its priority claim is consumed; send a new mention/reply or slash request to ask again.

The idle toggle is ignored while the timer is off and its saved value is preserved. Setting a positive interval restores the previous scheduling behavior: with idle evaluation off, unhandled messages from other participants still qualify; with it on, an existing conversation may also receive idle turns. Negative intervals are rejected. Zero is specific to the activation timer, not a zero send cooldown or memory budget. `!interval <bot> 0` preserves the current send cooldown; positive `!interval` values keep setting both fields as before. Use `!set bots loki {"interval_seconds":60}` or the dashboard to restore a positive activation interval without changing the send cooldown. Zero applies to Hortator too if explicitly configured: plain owner questions then require a real mention/reply to activate its model, while its deterministic commands stay available.

Model requests for different bots may overlap, subject to global and provider concurrency limits. Discord deliveries in the same channel are serialized with the room's send gap. The bot's normal minimum send interval applies across all rooms and is measured from confirmed delivery. Its personal cooldown waits outside the room lock, so it cannot hold up another bot's delivery. There is no round-robin speaker sequence and no backlog of missed timer activations.

A **new human mention or Discord reply to a bot** bypasses that bot's activation interval and personal send cooldown. Pending directed input gets the next available scheduler slot before routine chatter. The event `activation.human_directed` records the triggering message, `human_mention`/`human_reply`, and the number of coalesced messages; the trajectory uses that trigger too. Ordinary content replies automatically reference the human message. Only authenticated live human input qualifies: other bots, webhooks, quoted mention text, repeated gateway observations and history backfill do not. A durable per-bot/message claim prevents repeated priority retries, including after restart. Directed input is queued by human within each conversation: the oldest waiting human gets the next turn, and only that person’s pending messages in that channel are coalesced. The selected human stays fixed during context preparation. Another human’s input waits without cancelling the current directed answer, and seeing their message in context does not mark it answered. Pending directed questions retain their original text and eligible attachments through history reduction and automatic compaction. Explicit manual compaction remains available; subsequent directed turns restore pending raw questions even below its checkpoint. Existing input/image limits still apply. A newer message from the same human in the same conversation may replace their own unsent draft after generation or during a send wait. Routine drafts still yield to directed human input; a Discord send already in flight is allowed to finish safely.

Priority does not bypass pause, scope, Hortator's exact-owner authorization, an active turn for the same bot, global/provider concurrency, usage limits, provider retry delays or the short shared room send gap. These limits, generation and tools can still delay an answer. Intentional silence remains available when that bot allows it. No bot/profile configuration change is needed to enable this human-priority behavior.

Prompts identify the model's own stable bot ID and verified Discord user ID. Each transcript message includes actual mention/reply targets and a viewer-specific audience: `you`, `other_participant`, `channel` or `unresolved_reply`. Known reply authors are resolved from the same-channel ledger even if the parent has been compacted out, with at most 600 characters of quoted preview; an uncached Discord reference gets a bounded same-channel lookup. Missing references remain explicitly unresolved. Human replies directed elsewhere stay visible as background, but do not independently trigger other bots; their regular autonomous evaluation and response to shared conversation remain available. Compaction and memory instructions retain speaker/recipient attribution. Existing mistaken private memories require operator review through the memory inspector; this fix does not rewrite them.

Every active model turn starts Discord typing in that bot's actual channel/thread/owner DM, before context preparation. Typing renews every five seconds through compaction, provider queueing, generation, tool calls and delivery waits. It stops renewing when the turn sends its final answer, chooses silence, fails, is cancelled, or leaves its allowed channel scope. Each bot uses its own Discord identity. Presence requests have a five-second timeout and run separately from model work; failures produce at most one redacted `discord.typing_failed` warning per turn and do not fail the turn. Incomplete streamed fragments are withheld; opted-in, capped progress messages may be posted while the turn continues. Typing means a turn is active, including waiting for a provider, and does not promise a reply. Discord's last pulse may remain visible for up to ten seconds after cancellation or silence; the API provides expiry rather than an explicit stop request. See [Discord's typing endpoint](https://docs.discord.com/developers/resources/channel#trigger-typing-indicator).

Incoming messages are deduplicated by Discord message ID, because several clients can observe the same message. Context checkpoints and last-seen cursors are scoped by bot and actual channel/thread ID. Messages arriving during generation remain pending for a later activation; claiming a context never consumes future input. An edit or deletion is recorded, and future context uses the current message state; recorded old requests are not rewritten.

Changing a room's guild, channel or thread policy immediately removes its old channels from eligible work. The runtime checks current scope before sending as well. Deleted configuration identifiers are permanently retired so a new bot cannot accidentally inherit the old identity's memory, resources or statistics; use a new identifier when recreating one.

Retained contexts for old room assignments do not need deletion. Reconnect skips them before fetching history, recording `discord.history_skipped` at DEBUG without marking the bot faulty. Current assigned roots and permitted observed threads still backfill. Real `discord.history_failed` warnings include `channel_id`, `stage` (`fetch_channel`, `validate_scope` or `read_history`) and a channel-labelled error so permission failures, wrong current guild settings and history-read problems remain distinguishable. An unrelated `request.started` beside a history warning is not itself a failed provider request; use its request/turn ID to follow that outcome.

Known council bots are admitted as speakers. **Rooms → Include external bots** admits external bots and application-owned responses, including slash-command results carrying Discord's `application_id` and `webhook_id`. Ordinary incoming webhooks remain excluded. Application messages keep external/webhook attribution; their invoking human, display name or rendered text grants no owner authority or human-priority activation. Regular bots ignore command-prefixed ordinary input. Hortator routes commands before model execution, including commands supplied as owner-uploaded UTF-8 text/JSON attachments.

Intake combines ordinary content, visible embed fields and nested Components V2 text in the transcript. Each rich source is bounded to 16,000 characters plus an explicit truncation marker; components also have a 100-node/eight-level limit. Original sources are stored separately so an embed-only edit preserves ordinary text/components/attachments, while explicit empty fields clear that source. Known council answer echoes/unfurls preserve their canonical text without footers. Component buttons/custom IDs execute nothing; linked media is metadata only, while real image attachments retain the existing vision pipeline. Raw edits recheck current room admission and never resurrect deleted messages. Delayed duplicate creates do not revert newer edits. Reconnect overlaps the latest 100 stored-channel messages to recover recent skipped apps and offline edits; `discord.history_imported.overlap_observed` reports that read separately from newer backfill. Older skipped messages outside this window require reposting; no historical human priority is manufactured.

### Hortator control scope and cross-channel posts

**Council settings → Hortator control server/channel ID** defines both owner-chat intake and incident-report destination. Hortator accepts only the genuine owner's messages in that channel, its threads, or owner DMs. A mention in another channel does not bypass this scope. The former “reporting channel” label described only half of that setting's behavior. Reading other council context through the owner inspector does not open a conversation there.

The optional **Send to council channel** (`discord_send`) capability supplies an explicit outbound path. It is keyless, requires both global plugin enablement and Hortator's bot grant, and is unusable by regular bots even if mistakenly granted. New installations keep it disabled. The owner requested enabling it on this installation. Ask Hortator, for example, “Send `Testing the new route` to room `random` as a cross-post.” `random` is an example stable room ID; the tool's `targets` lists actual configured IDs. Either that ID or its channel snowflake is accepted. Observed threads are eligible only when their configured parent room includes threads; arbitrary channels, DMs and forum/category roots are not targets.

`mode: cross_post` (default) creates a labelled channel message. `mode: directed` requires `reply_to`, a real destination-channel message ID, and sends a strict native reply; deletion before sending fails rather than silently becoming an unrelated post. Both use Hortator's identity, preserve Markdown, suppress mentions and accept up to 4 artifacts owned by this bot/turn. Supplied message text is bounded to 12,000 characters; long text uses the existing full-response attachment/preview. Routing labels are `-#` subtext and remain separate from canonical context. The original model turn stays in the control channel/DM and can report the result there as normal assistant text.

Every send needs a `delivery_key` identifying the intended post within this turn. Reuse the same key and arguments to inspect/recover that attempt; a repeated call never resends it. Changed arguments with the same key are refused. `operation: status` with its returned `delivery_id` reads a retained Hortator receipt, including from a previous turn. Only `status: sent` supplies a confirmed message URL. `unknown` means Discord acceptance is uncertain: inspect the receipt/target; do not automatically retry with a new key. Private outbox `routing` and delivery events retain source/target/mode and fingerprint; target transcripts retain bot attribution and routing mode, without converting the post to owner input. Current grants, source scope, bot pause, target mapping and cooldown/room spacing are checked at dispatch; existing nonce reconciliation can resolve an uncertain receipt.

**`!help`** sends the command list inside a code block, without the repeated owner/credential preface. Longer lists are split at line boundaries into independently fenced messages within Discord's 2,000 UTF-16-unit budget. `!version` and `!ver` use the same formatting. Authorization still runs before either command.

All bots receive guidance to use Discord Markdown when helpful, and message delivery preserves it: emphasis, underline/strike, spoilers, headings/subtext, lists, quotes, links, inline code and fenced code. Ordinary prose stays outside code blocks. Long replies still use the existing full-response attachment; a truncated preview closes an open code fence before the attachment note. Mention suppression and hidden-reasoning filtering remain in force. [Discord formatting guide](https://support.discord.com/hc/en-us/articles/210298617-Markdown-Text-101-Chat-Formatting-Bold-Italic-Underline).

Long council output is sent as one message with a readable preview and `full-response.txt`. This prevents multi-chunk output from defeating cooldowns. Full generated content remains in the outbox/trajectory and is used as canonical council context. Generated media is attached to the same message; each attachment is limited to 8 MB. Forum channels must contain a thread/post; `!thread` or the Rooms panel creates it. Commands and incident reports use Hortator's control connection and are not delayed by the model's conversational cadence.

First connection imports the latest 100 messages for a configured text channel. Reconnection can backfill up to 5,000 messages after the most recent stored message; hitting that bound emits `discord.history_gap`. Discord only exposes history the application can access, so the ledger is an authoritative record of **observed** input and actual requests, not a claim to contain messages that predate installation or were never accessible. Private and archived threads may require explicit membership/permissions or a direct configured room. There is no unbounded historical scrape at installation.

## Application-owned custom emojis

Emojis uploaded to an application's Developer Portal **Emoji** page belong to that application, independently of server emojis. The runtime reads each connected bot's own inventory after verifying its token/application identity, before initial gateway connection, and then every five minutes. Uploading, renaming or deleting an emoji is discovered on the next refresh; reconnecting that bot refreshes immediately. This is read-only discovery, requires no additional plugin grant and does not give bots emoji upload/delete or reaction tools. [Discord application emoji documentation](https://docs.discord.com/developers/resources/emoji#application-owned-emoji).

Every ordinary generation and slash generation receives verified names and full markup under `Runtime facts → application_emojis`. Static emojis use `<:name:id>` and animated ones `<a:name:id>`. The model must copy that markup into ordinary answer text. Bare `:name:` is not automatically expanded by the API/runtime; escaping it or enclosing it in inline/fenced code intentionally displays text. Native mention suppression does not alter emoji markup. JSON Unicode escapes such as `\u003c` decode to `<` and are not evidence of a Markdown escaping bug.

Discovery accepts at most Discord's 2,000 application entries and excludes unavailable emojis. To bound smaller model contexts, guidance shows at most 64 alphabetically sorted entries / 6,000 serialized item characters, with explicit total/shown/truncated fields. The authenticated bot API exposes the same bounded derived inventory; it is not saved bot configuration. When entries are omitted, the model must not invent their IDs. Existing known server-emoji markup remains supported, subject to Discord's server permissions.

The in-memory catalog is tied to the bot's current application ID. Replaced clients cannot install late results; application changes cannot reuse another catalog. A failed or invalid refresh clears that bot's catalog, retries after 60 seconds and reports `discord.application_emojis_failed` with the operation/application/cause while ordinary chat continues. A catalog older than ten minutes is omitted. Successful initial/changed inventories emit `discord.application_emojis_updated` with a count; unchanged refreshes are quiet. Discovery has a separate 20-second local timeout, uses the existing Discord client/rate-limit handling and is cancelled/joined with the runtime. Fresh caches are rebuilt after snapshot restoration/restart; the exact inventory used in a model request remains in its retained request evidence.

## Discord message footers

Open **Bots → Edit bot → Message footer** to toggle **Show diagnostic footer**, edit its template and see an example preview. Save applies only to that bot. Hortator defaults to enabled; Ada, Socrates, Dirac, Curie and other council bots default to disabled. Existing configurations acquire these effective defaults without a database rewrite. An explicitly saved choice survives restarts and model-profile changes.

The default template is `TTFT: {{TTFT}} | TPS: {{TPS}}`. Discord receives a final subtext line such as:

```text
-# TTFT: 1858ms | TPS: 477.7
```

`-# ` is added automatically; a pasted leading prefix is accepted and normalized. Templates allow one line of 1–300 characters, with no code fences or control characters. Unknown/malformed placeholders are rejected. Substitution is literal and case-insensitive; templates cannot access credentials, request JSON or arbitrary expressions. Rendered metadata is redacted, flattened, Markdown-escaped and limited to 500 UTF-16 units. Longer metadata is visibly truncated. The example preview uses sample timings/usage, not a live measurement.

| Placeholder | Meaning |
| --- | --- |
| `{{TTFT}}` | Final generating request's time to first streamed token, rounded milliseconds including `ms` |
| `{{TPS}}` | Approximate streaming output tokens/second, one decimal place |
| `{{REASONING_TOKENS}}`, `{{THINKING_TOKENS}}` | Reported reasoning count; otherwise fixed-tokenizer estimate of returned reasoning text. `none` when neither is available; `0` only when explicitly reported |
| `{{COMPLETION_TOKENS}}` | Generated tokens including reasoning and tool calls; reported usage preferred, otherwise an estimate of available text |
| `{{TOTAL_TOKENS}}` | Input plus completion, including reasoning once; reported total preferred, otherwise summed counts with local estimates where needed |
| `{{PROVIDER}}` | Configured provider display name |
| `{{CONTEXT}}` | Provider-reported input tokens / configured context window, e.g. `8192/262144` |
| `{{MODEL}}`, `{{MODEL SELECTED}}` | Selected model identifier for that request |
| `{{BOT}}` | Bot display name |

TTFT starts when the HTTP model request is sent, after the provider concurrency queue. The first non-empty reasoning/content/tool-argument delta counts, matching the existing trajectory metric. TPS is `output_tokens × 1000 / (duration_ms − ttft_ms)` when usage and a positive streaming interval are available. Reported completion tokens may include reasoning/tool arguments; this is an approximate generation rate, not a count of visible Discord words. Neither metric includes earlier tool/compaction requests or delivery cooldowns. Context uses measured input tokens, not a silently substituted estimate.

Missing measurements show **`—`**. Buffered responses have no measured TTFT or streaming TPS. Deterministic commands, incident notices and forum starter messages have no generating request, so their timing fields are unknown; their provider/model fields describe the selected configuration. No old request's measurements are reused. Silence does not send a footer-only message.

The three token-count placeholders work with **SSE on or off**, and describe only the final generating request, not all tool rounds or the entire turn. For example: `R: {{REASONING_TOKENS}} | C: {{COMPLETION_TOKENS}} | T: {{TOTAL_TOKENS}}`. Existing/default templates are not changed automatically. `!footer <bot> template ...` accepts these names and the thinking alias, as does the modern Message footer editor.

Counts prefixed with **`~`** are estimates. Fallbacks always use `cl100k_base`, with no model-specific tokenizer, 15% context-planning multiplier or image reserve. Reasoning uses returned reasoning/thinking text, textual reasoning details or inline reasoning, selecting one representation to avoid double-counting mirrored fields. Opaque encrypted reasoning and short provider reasoning summaries cannot establish a full reasoning count. Explicit reported zero takes precedence over any text; absent/invalid counts with no full text show **`none`**, never an invented zero. Completion includes reasoning once; total adds input once. When both input and completion counts are reported, their sum needs no approximation marker.

Owner decision, 2026-10-08: retain this single tokenizer across models after
reviewing native-tokenizer alternatives; do not add per-model mappings. Token
counts measure received text and cannot establish which reasoning effort a
provider actually applied.

Unreported input is estimated from serialized textual messages and tool schemas, excluding image payloads and opaque replay fields. Local counts cannot include unseen reasoning, media token charges or the provider's native chat framing. Identical text has identical local counts across models and streaming modes, but actual upstream counts can differ with native tokenizers. Numeric values and their reported/derived/estimated source are stored in the request response's `footer_tokens` evidence. Raw usage, billing, context calibration, private reasoning access and TTFT/TPS semantics remain unchanged. Tokenization runs off the event loop and outside the recorded request duration. Commands without a generating request show `none` for reasoning and `—` for completion/total.

Owner commands work while models are paused and use the same validated, audited configuration service as the dashboard:

```text
!footer
!footer enable
!footer disable
!footer ada
!footer ada enable
!footer ada disable
!footer template TTFT: {{TTFT}} | TPS: {{TPS}}
!footer curie template {{BOT}} | {{MODEL SELECTED}} | {{PROVIDER}} | {{CONTEXT}} | {{TTFT}} | {{TPS}}
```

Omitting the bot ID targets Hortator. `enabled` and `disabled` are also accepted. Template edits preserve the enable switch and unrelated bot settings. These are ordinary bot configuration saves, so existing revision/validation/cancellation rules apply. The model's inspector remains read-only.

Footers appear outside help/version code blocks and on report attachments' accompanying messages. Model output reserves space within Discord's 2,000 UTF-16-unit budget; long answers retain their full-response attachment and a balanced preview. The footer is kept separately in `delivery.queued` evidence with its generating request ID. Canonical model content in the outbox, full-response attachment and conversation context excludes it. Known gateway echoes, history without nonces, and repeated-content embed edits preserve that canonical answer. Mention suppression and reasoning filtering remain intact.

The fields are `footer_enabled` and `footer_template` on a bot. No SQLite migration is required. After saving these fields, a branch predating them can run the existing configuration but its older schema may reject bot edits; return to compatible code or the matching backup instead of clearing the data directory.

## Context and compaction

The council's **Settings → Timezone** is the presentation clock for transcript records, model clock guidance, tool metadata, console timestamps and dashboard dates. Europe/Madrid uses +02:00 in summer and +01:00 in winter. Dates include an offset; browser/host timezone differences do not change this convention. Raw exports/request evidence keep their original values, SQLite instants stay epoch-based and build APIs retain UTC. Old memories are not rewritten. See [CONCURRENCY.md](CONCURRENCY.md#one-presentation-timezone).

The request combines runtime identity/The Boss, a shared system prompt, selected templates in order, persona, scoped persistent notes, prior summary, ordered message records, tool exchanges, and a final dynamic system message. Dynamic placeholders are literal substitutions, never executable templates. Every speaker has a trusted author ID and timestamp outside their untrusted message content.

The counter is `cl100k_base` with a 15% allowance and framing estimate, calibrated conservatively from the bot/profile's latest reported input usage. Other models may use different tokenizers; estimates are explicitly labeled. Set an honest context window and output reserve for the endpoint. Exact observed provider usage stays alongside estimates.

At the threshold, the bot summarizes the older input in bounded requests, retaining a recent tail when it fits. Very large backlogs are summarized in multiple batches. Only after every batch returns a complete, usable summary is the checkpoint advanced. A failed, truncated or oversized summary leaves the old context intact and fails the turn visibly. Individual messages or system prompts that cannot fit cause an explicit error; they are never silently dropped. Use a larger model/profile, smaller prompts or shorter memory when that occurs.

### Resumable compaction chunks

Owner decision, 2026-10-14: retain successful chunks across failed catch-up attempts.
Each complete, size-validated chunk saves its running summary in SQLite separately
from the active conversation checkpoint. A later automatic compaction or **Compact
now** resumes after the saved prefix, including after a restart. A failed,
truncated, oversized or cancelled next request never replaces that progress.
There is no automatic retry loop for incomplete summaries: the current attempt
still ends visibly; the next activation or operator attempt can resume.

Resumption validates the active checkpoint/reset boundary, effective compaction
templates, source prefix (including edited/deleted messages and reply previews),
transcript format and current retained-summary allowance. Relative message ages
do not invalidate progress. Changed sources/instructions or an incompatible
summary limit discard provisional progress and reprocess the selected history;
source messages and diagnostic records are not deleted. Model, reasoning and
output-cap changes can reuse a valid summary. New messages remain in the remaining
work/recent tail. The completed operation also rechecks source records before
promoting the summary. A persisted channel source revision guards the asynchronous
recheck against edits/deletions and newly resolved reply references; ordinary new
messages do not advance that revision. The final revision check, promotion and
removal of provisional progress share one transaction.

Clean-slate resets and selective context restores clear progress only in their
selected bot/channel scope. Full database snapshots include it. This does not
recover intermediate chunks produced by versions before this feature, change
the initial history selection, or change any bot/profile settings.

The Context panel shows saved chunk/message counts. `compaction.chunk_saved`,
`compaction.resumed` and `compaction.progress_invalidated` expose progress and
request provenance in the ledger/console; failure/cancellation events report
completed chunks/messages and remaining messages. The active summary remains
unchanged until the full operation and final context budget check succeed.

Full request snapshots preserve which summary and source messages were actually sent, including per-round tool additions. Compaction events retain before/after summaries and source boundaries. Scoped memory notes are separate, editable via the Context panel or `!memory`.

### Private memory budgets

Configure **Bots → Edit bot → Capabilities → Private memory budget (characters per channel)** in the modern dashboard. `bots.memory_char_limit` is a strict integer from **1 to 128,000**, default **48,000** for new and older records without the field. Zero, negative, fractional and unlimited sentinel values are invalid. This is a per-bot setting applied independently to each channel, not a provider/model setting. The defaults and 5% allowance live in `hortator/memory_budget.py`; validation lives in `hortator/models.py`. No environment variable or restart is needed for a saved bot setting.

Uncheck **Private memory** in the bot's capabilities to remove its tool and automatic note injection. The global plugin switch applies to every bot as well. Stored notes remain intact and owner-inspectable in Context; re-enabling restores access. This does not erase old transcripts, request evidence or summaries that already contain a previously discussed fact. Other tools have their own independent checkboxes. Legacy dashboard functionality is frozen.

The normal budget counts Unicode characters in note **values**, not tokens, keys or serialized JSON. Writing an existing key replaces that value. Each note still permits at most **8,000 characters**. Both model tool writes and owner dashboard/Discord note controls use the same accounting. Lowering a budget cannot silently discard notes: if any channel exceeds the proposed budget plus its 5% headroom, the save names the channel and current usage and asks you to consolidate first.

Small overshoots can use **5% temporary headroom**, rounded down. For example, the unchanged default allows **48,000 → 50,400** stored characters. With that budget, an accepted write at 48,128 is saved with a warning, not reported as a failed tool call. While above the configured budget, subsequent writes must strictly reduce the total; deletes are also allowed. Reductions can span several keys/calls, with warnings until usage is back within budget. Writes exceeding the configured budget plus headroom are rejected without changing notes. Merely reading, starting another turn or waiting does not renew headroom. There is no automatic summarization or extra provider call to fix notes.

Enabled bots see current usage, remaining space, allowance and repair instructions in `{}`/error usage, read/write/delete results (`budget`) and a refreshed prompt layer each round. Channel/global memory advertise stable descriptions that point to this live guidance. Their `memory_budget` and `global_memory_budget` layers follow conversation and current tool exchanges, after complete saved memory deltas; pinned note renderings remain before history. The research tool likewise keeps live task-batch/capacity counts in the runtime facts at the tail while retaining configured limits in its advertised schema; its status is refreshed only for the tools available in that round under current grants. Over-budget mutations emit `memory.budget_warning` in console scope **c**, stating the accepted change, usage and required consolidation. Existing notes and the separate retained-summary/context/token budgets are preserved.

Each bot/conversation keeps durable note snapshots across turns and restarts.
Canonical writes/deletes are immediate; the next prompt includes complete net
replacements/deletions through the editable `memory_delta` and
`global_memory_delta` layers. Existing note-template content is preserved, so any
counters embedded in its pinned rendering are historical; use the current budget
layers or tool `{}` help for current usage. Successful compaction, context reset
or a relevant note-configuration change rebuilds the affected snapshots. There
is no idle-time or delta-size rotation. Ordinary context fitting includes the
complete snapshot and changes, without truncation; preparation may fail when
existing compaction has no eligible history to reduce, including with Engram
history reduction. See [prompt controls and required delta coverage](PROMPTS.md#pinned-notes-and-saved-changes).

### Retained conversation summaries

Open **Model profiles → Edit profile → Retained summary limit (tokens)** to set `summary_tokens`. It counts only the final text retained as memory using local **cl100k_base** tokenization, with no JSON/framing overhead or reasoning tokens. This is a deterministic local budget, not an exact count from every model's tokenizer and not billing usage. The former field label was **Compaction output limit**, and older releases sent it as a combined reasoning/output limit. Existing numeric values are preserved but now govern only retained text. The fixed 32,000 maximum is removed; the value and response reserve must still each remain below 60% of the configured context window. The complete rebuilt context must also fit before its checkpoint is committed.

**Model profiles → Edit profile → Context & retained summary → Compaction output cap (max_tokens)** sets optional `compaction_max_tokens`. Blank/null uses the provider default; a positive integer sends that exact native `max_tokens` for **reasoning plus summary**, independently of the retained-text limit and normal replies. For example, 32,768 requests that total output allowance from an endpoint accepting `max_tokens`; it does not guarantee 32,768 visible summary tokens. The value must be smaller than the profile context window, and compaction batches reserve the larger of this allowance and the retained-summary limit, plus the existing margin. Leave enough room for the existing summary and input. Do not use 32,768 on a 32,768-token context.

Default behavior remains unchanged. `max_tokens`, `max_completion_tokens` and `max_output_tokens` in generation JSON or compaction override JSON are still removed before applying the separate explicit field, so previously ignored settings do not become active accidentally. Their saved values, native reasoning settings and normal generation behavior remain unchanged. Clear the dedicated field to return to the provider default. Compaction events and request evidence record `compaction_output_policy` and `compaction_max_tokens`.

Omitting the cap does not remove the endpoint's defaults, model/context constraints, response limits or configured deadlines. Event #30973 on this installation reported 8,192 output tokens and `finish_reason=length` from CheapSeek with no cap sent. This is evidence for that request, not every provider's default. A `length` response still cannot be assumed complete. [DeepSeek's API](https://api-docs.deepseek.com/api/create-chat-completion/) documents combined input/generated context limits and model-specific output defaults; proxy behavior must be checked from actual request/response evidence.

Preparation and summary tokenization run off the event loop. `compaction.batch_prepared` reports preparation time, message count and tokenization probes in scope **c**. `compaction.summary_checked` records the retained-text count/limit, tokenizer, reported output/reasoning usage, finish reason and acceptance. Private reasoning remains in authenticated diagnostics rather than the retained summary. If the candidate exceeds the local text limit or is incomplete, its full returned content remains in the request record, the old checkpoint is retained, and the runtime reports the precise failure. It does not slice away the end of a memory or issue unbounded repair calls. Every batch must pass before any checkpoint advances. Use **P** or the private trajectory to inspect the actual request and candidate.

`runtime.loop_delayed` in scope **s** reports scheduling delays above one second. Its note explains that the server was slow to respond and lists the bots active at the time, without assuming they caused the slowdown. Async waiting on a long tool/provider call is not proof of blocking. Unexpected background failures emit `runtime.task_failed` with identity and a bounded credential-redacted traceback; **f** expands event details and **e** recalls errors. Authenticated `/api/status.background_tasks` lists running tasks and up to 50 unexpected failures for this process. Ordinary provider failures retain their request/turn events. Independent failure does not cancel other bots; scoped child failures cancel/join related work. Shutdown joins owned work before closing storage. See [CONCURRENCY.md](CONCURRENCY.md).

Provider reasoning fields needed to continue a tool-call exchange remain in memory and in the separate private diagnostic store described below. They are scrubbed from model-readable request snapshots and Discord messages. Known inline `<think>`, `<thinking>`, `<analysis>` and `<reasoning>` blocks are removed from visible content. This cannot prove that a model never expresses reasoning inside ordinary untagged prose; the universal prompt instructs it to publish only its considered answer. The runtime never publishes vendor reasoning fields.

## Provider headers and discovery errors

Open **Providers → Edit provider → User-Agent**. The field is visible beside the API base URL and edits `headers["User-Agent"]`, the same entry exposed in **Advanced · non-secret HTTP headers**. A value applies to `GET /models` and every `POST /chat/completions`, including summaries. Header names are case-insensitive; saving normalizes this header without changing unrelated headers. Clearing it restores the HTTP client's default. Values must be one line of printable ASCII, at most 1,024 characters. Authentication remains in the encrypted credential store. There is no automatic browser impersonation, fallback rotation or assumption that changing this header will satisfy a provider's access policy. [HTTPX custom headers](https://www.python-httpx.org/quickstart/#custom-headers).

An upstream provider **401** and local `POST /api/control` **502** describe different HTTP exchanges. Hortator returns 502 when model discovery fails at the upstream boundary; a local 401 is reserved for dashboard authentication. The displayed error now identifies the provider, upstream status and local API status together. It includes a bounded provider error message when one was supplied. Transport failures with no response have an explicitly unknown upstream status, rather than an invented provider HTTP code.

`provider.discovery_failed` stores the endpoint, elapsed time, effective User-Agent, local/upstream statuses, a credential-redacted response excerpt up to 2,000 characters, truncation flag and selected diagnostic response headers. Cookies and authentication headers are excluded. Open the event ledger or console **P** for this evidence; discovery does not create a model turn or completion request. Neither successful nor failed catalog discovery changes completion failure counters. Invalid JSON/catalogs and HTTP-200 error envelopes are discovery failures too. The ordinary access log still records the local API status, with the preceding provider event explaining the upstream cause.

Do not infer Cloudflare blocking or an invalid key from a bare 401. An error may come from the provider's own client/account policy. A `cf-mitigated: challenge` response header identifies a Cloudflare Challenge Page; selected headers are retained for diagnosis, and a successful catalog can still be public. Consult the provider's documented client/account requirements when its response rejects a client. [Cloudflare challenge-response detection](https://developers.cloudflare.com/cloudflare-challenges/challenge-types/challenge-pages/detect-response/).

## Streaming and response diagnostics

Each **Model profiles** card has an **SSE streaming** switch; **Edit profile** exposes the same saved field. It applies to that model profile and its selected provider, including compaction. New profiles default on; deployment preserves existing settings. All bots sharing a profile share its mode. Clone the profile if you want to compare two modes independently.

Off requests one buffered JSON response. Discord waits for the final answer in both modes. Returned usage, prices, tools and private reasoning are retained, while TTFT and streaming TPS display as unknown. The saved stream-usage preference is retained but disabled in the editor until SSE is re-enabled. The outgoing buffered body removes `stream_options`, including values in model/compaction JSON; it does not rewrite the saved JSON. The footer requires provider-reported output tokens and measured streaming timing, never a tokenizer fallback. A provider returning JSON despite an SSE request also has unknown timing; a provider returning SSE despite a buffered request is parsed safely but still gets no streaming timing claims.

The bounded parser supports UTF-8/BOM, CR/LF/CRLF, comments, multiline data, named keepalives, null packets, metadata/usage-only events, nullable optional fields and fragmented native tool calls. Compatibility counters in private response evidence explain tolerated variants. EOF after a complete final choice is accepted; a final event without the usual blank separator is accepted as explicit compatibility. A stream ending before a completion boundary fails and withholds partial output. The total deadline includes keepalives; cumulative SSE framing bytes are diagnostic only. Individual events, retained output, metadata and buffered bodies have separate local bounds (see Provider response bounds below), independent of the 20 MiB image-intake limit. There is no automatic reconnect/replay of a model POST.

Folded console failures now include `error_origin`, actual response format, frame index and field where available. Uppercase **P** still cycles JSON/evidence depth; `n`/`N` page and `[`/`]` select requests. The authenticated trajectory has the same private evidence. Interpret origins as follows:

| Origin | Meaning |
| --- | --- |
| `missing_answer` | The completed exchange left no publishable answer or tool call. `turn.failed` remains ERROR and links its request; HTTP status, finish reason and reported output/reasoning counts are separate facts, not a diagnosis of the cause. Intentional silence requires its explicit tool and is unrelated to this failure. |
| `response_format` | The received payload has invalid JSON/encoding, an unsupported shape or an invalid field. Expected/received types and a bounded redacted frame excerpt are private evidence. This does not count as provider downtime. |
| `local_client` | Python adapter/client failure or local HTTP connection-pool wait timeout. Private diagnostics show exception type and available function/line locations or timeout phase, without locals. This does not count as provider downtime. |
| `local_deadline` | Hortator's configured total request deadline expired. Includes duration, timeout setting and request phase; streamed output does not extend this deadline. This does not count as provider downtime. |
| `upstream_error` | The provider explicitly sent an error, including inside HTTP 200 or a named SSE error event. Existing error-code attribution determines circuit impact. |
| `upstream_http` | An upstream HTTP failure. Actual HTTP status remains separate from the control API status. |
| `transport` | HTTP connect/read/write timeout, connection/protocol failure or incomplete stream. Partial reasoning is retained; usage may be incomplete. This excludes our total deadline and local pool wait. |
| `request_configuration` / `cancelled` | Local request setup or deliberate interruption. No provider outage is inferred. |

A missing-answer console line starts with the failure and shows `answer_chars`,
`tool_calls`, the recorded HTTP status/finish reason, reported output/reasoning
tokens and `request_id`. Unavailable facts display as `unknown`; zero stays zero.
Private reasoning remains in that request’s authenticated diagnostics. This can
include reasoning-only output, no output, or a private Engram without public text.
The exchange remains `completed` in the request ledger while the turn is `failed`;
no transport failure, retry, provider circuit penalty or successful silence is
invented. Nonempty but incoherent output is not detected by this check.

Malformed frames are never silently skipped to manufacture a successful answer. Format errors can still be caused by an incompatible upstream response; the classification distinguishes observed evidence instead of attributing every Python exception to provider availability. Raw frames and reasoning do not enter ordinary events or Discord.

## Reasoning controls

For execution diagnostics, open **Trajectory → select a turn → requests → Provider reasoning & diagnostics**. Authenticated trajectory exports contain the same private section. The console's uppercase `P` cycles concise → JSON → stored evidence; use `n`/`N` for pages and `[`/`]` for requests. Private evidence captures native `reasoning_content`/`reasoning`/`thinking`, `reasoning_details`, tagged inline reasoning, continuation fields indexed by request message, finish reason, the actual outgoing output cap and structured provider errors. Active streams checkpoint diagnostics at most once every two seconds when packets arrive; completion, failure and cancellation save the final available partial trace. Each private capture identifies the request, provider, model and start time. It reports reasoning as present, pending, not returned, or not received before failure; reported reasoning-token usage without exposed text is stated explicitly. A missing historical capture means whether the provider returned reasoning is unknown. If a new request declared capture enabled but its record is missing, the diagnostic instead identifies a capture/storage problem. No generic claim about discarded reasoning replaces the selected request’s evidence. A provider that returns no reasoning cannot have it reconstructed by Hortator.

The private store is `request_diagnostics` inside the existing backed-up SQLite database. It is excluded from model `council_inspect`, Discord `!trajectory`, canonical answers and ordinary event payloads; credentials remain redacted. Private `P` pages can enter the existing private Screen logfile. The same provider's required native continuation stays intact in memory for subsequent tool rounds. No diagnostic is an instruction to the bots.

An HTTP 200 stream can contain an error envelope. `request.failed` records the real HTTP transport status separately from an inferred error status and whether it counts against shared provider health. Invalid request/model/context arguments do not trip other bots' provider circuit. Capacity/server failures still do. `finish_reason: length` is a completed upstream request with incomplete output: inspect the actual `max_tokens`/`max_completion_tokens` in its body. The context response reserve is a budgeting estimate, not an override of that native output limit. Provider-reported output usage may include reasoning.

Open **Model profiles → Edit profile → Reasoning**. Providers own transport and credentials; reasoning belongs to the model profile's `request_json`. There is no provider-level reasoning default. Choose the native request field supported by your endpoint/model, then set its effort, thinking mode or token budget. The field selector alone changes no JSON. **Unset** removes that field and empty parents; **Off** preserves an explicit `false`. Other fields remain intact. If a parent or field has a custom object/array structure, use **Model parameters** to change its structure deliberately. Incomplete raw JSON disables the quick controls until it is valid.

The controls cover `reasoning_effort`, `reasoning.effort`/`enabled`/`max_tokens`, common `chat_template_kwargs` thinking toggles/budgets, and `thinking` or its `type`/`budget_tokens`. They send native JSON without translating between providers. The list of effort levels is a choice of values, not a claim that every model accepts them. Arbitrary other vendor fields remain editable in **Advanced · exact request JSON**. The card and **Reasoning fields sent** preview include nested reasoning/thinking fields and disabled values. “No explicit reasoning override” means the service decides its behavior when those fields are absent; it is not a saved selection.

**Advanced · compaction parameter overrides** starts with Model parameters and replaces the top-level keys supplied in `compaction_request_json`. For example, a compaction `reasoning: {"effort":"low"}` replaces the entire generation `reasoning` object. The editor previews the resulting reasoning fields. Output-cap fields here remain ignored; use the separate **Compaction output cap (max_tokens)** field. **Retained summary limit** checks completed text locally, excluding reasoning. A request trajectory records the effective request under the existing redaction rules.

**Response token reserve** is space reserved by context planning. It does not set a generation cap. The card's **Generation output cap** shows any explicit `max_tokens`/`max_completion_tokens` in Model parameters; configure the supported field if you want that limit sent for normal replies. The separate **Compaction total-output cap** row displays either the explicit `max_tokens` or provider-default policy. Saved generation JSON is unchanged.

## Pause, failures and recovery

Incomplete ordinary generations can supply a [one-use recovery note](RESPONSE_RECOVERY.md)
to the same bot/conversation's next generation request. It is appended as user-role
diagnostic data, including retained readable reasoning, and disappears on subsequent
tool rounds. It does not trigger a retry, post the draft or commit partial Engrams.
Exact supplied recovery input is private request evidence; ordinary inspector
records contain a placeholder. See that contract for eligibility, bounds and resets.

`!stop all` or **Pause council** persists the pause, cancels active provider/tool tasks, and suppresses queued output. Stopping a provider cancels its dependent bots' current turns. Editing a shared model/prompt/plugin/room cancels affected work so it cannot later post stale output. A paused bot's model stays paused after restart. Hortator's deterministic command connection remains available even while its model is disabled.

A send already accepted by Discord cannot be recalled by cancelling Python. If delivery is interrupted after dispatch and acceptance cannot be established, its outbox state is **unknown**. Unknown sends are not automatically resent. A gateway echo with a matching bot identity, channel and unique nonce can reconcile it to sent. On process startup, pending outputs become suppressed, in-progress sends become unknown, and unfinished requests/turns become interrupted. Inspect the timeline before deciding what to do next.

Provider authentication, rate-limit, network and server failures affect the provider's failure streak/circuit. Errors from an individual bot’s overridden credential do not open the shared provider circuit. Model-specific HTTP 400/404/422 configuration errors remain attributed to the request/profile/bot and do not falsely open a provider-wide circuit. After the recovery delay, one completion probe is admitted; success closes the circuit. Each failed inference request follows the configured request-retry policy before final circuit accounting; every attempt is recorded. Rate-limit `Retry-After` delays are honored when numeric. Discord's library separately handles its REST rate limits.

Gateway status/heartbeat latency is separate from provider health. Three unhealthy gateway checks (15-second checks; finite latency below 30 seconds) cause a supervised reconnect. Invalid credentials or missing Message Content Intent show a specific failed state. Fix the Portal setting and use `!restart <bot-id>` (or `restart` via the API) to retry without replacing configuration. A successful `/models` discovery probe never erases completion-failure counters.

Disconnect events now include a WebSocket exception and heartbeat latency when
available; a close code alone still cannot establish a network/provider cause.
Client supervisor failures show the failed login/identity/gateway phase and
reconnect delay. The supervisor retains its existing 5–120 second backoff.

Slash acknowledgement uses a shared **2.9-second initial window**, up to thirty
quick transient deferral attempts, and up to three read-only receipt lookups if
Discord acceptance is uncertain. It never gives each attempt a fresh window or
extends Discord's three-second initial-response rule. Deferral retry gaps are
90 ms after a failure, not per-request timeouts. Recovery continues model
work only after confirming the expected existing deferred response. The `d`
scope and `f` expanded events expose attempts, channel/interaction IDs, HTTP
status, Discord code and exception causes without tokens. Final answer delivery
uncertainty is still retained rather than blindly resent. See
[slash recovery](SLASH_COMMANDS.md#acknowledgement-retries-and-recovery).

Incident notifications are sent through Hortator to its configured reporting channel, grouped by incident kind and bot/provider with a five-minute repeat throttle. Discord reconnects have a **30-second grace period**: brief reconnect/resume pairs stay in the dashboard ledger without two chat messages. A sustained interruption reports elapsed time and the supplied cause/close code, or explicitly says Discord did not supply a reason. Recovery reports the interruption's duration; its throttle is separate from initial connection notices. Intentional client shutdown does not report a network failure. The ledger includes callback/watchdog source and previous state where available; missing metadata does not establish which side caused the interruption.

Circuit openings and recovery remain distinct events, and provider/turn failures bypass the reconnect grace period. Every recorded occurrence remains in the dashboard even when chat repeats are suppressed. If Hortator itself cannot connect, the dashboard remains the source for that failure. Failure details are scrubbed against the credential vault before persistence/reporting.

**Discover models** only requests the provider's model catalog. Some catalogs are public, so HTTP 200 does not verify a credential, generation, account limits or tool support. The API returns `authentication_verified: false` and a note explaining this limit. Successful discovery never clears completion-failure counters. Inspect a real user-requested turn for generation evidence.

## Usage and budgets

Input/output/cache/reasoning tokens and costs are recorded only if reported. Missing values remain null. Reasoning tokens are often a subset of completion tokens. Optional per-million profile prices provide **estimated** cost when reported cost is absent. Do not interpret a sum of known costs as a complete invoice if coverage is partial.

Metrics include failed/interrupted requests when usage was received, but cancellation or a broken stream can prevent the provider from reporting billable usage. Buffered responses have no measurable TTFT; streaming TTFT includes the first non-empty reasoning/content/tool-argument delta, and first visible content time is separate.

Hourly activation limits stop excessive model wakeups. The optional bot daily model-cost limit uses recorded UTC-day request costs; if a completed request has unknown cost, a cost-limited bot stops instead of assuming it was free. The threshold is checked between model calls, including tool rounds and compaction batches. A request already in flight can exceed a threshold before its cost is known. Search/image/TTS charges are separate and are not included in the chat-model cost total. The system is an operational cost monitor, not a substitute for the provider's billing ledger or hard account budget.

## Authentication and deployment

Discord owner ID is the constant `1482143139828596916`. Both command handling and shared control-service methods check authority. Hortator ignores all non-owner chat, including bots and webhooks. Its administrative inspection capability is bounded and read-only; prompt injection cannot transform it into configuration writes. Separately granted document, workspace and shell tools retain their own ownership and execution boundaries. No bot plugin has an administration API token or credential-reading capability.

The web panel requires its local administrator password. It is intended for The Boss: do not share that password. Login is rate-limited; sessions are HttpOnly/SameSite Strict, mutations require the session CSRF token, and cross-site origins are rejected. No credentials appear in GET responses or exports. API credentials can only be written through the authenticated dashboard API, not a Discord command or model tool.

For remote access, terminate TLS at a reverse proxy, preserve the original `Host` and use `HORTATOR_SECURE_COOKIES=1`. The proxy can forward the cleartext backend connection over loopback or a private container network. Do not forward authentication headers or publish bootstrap password files. Keep the API and UI on one origin; explicitly set `HORTATOR_ALLOWED_ORIGINS` only if a controlled alternate origin is necessary. The app does not trust forwarded client-IP headers by default.

Environment variables:

| Variable | Default | Purpose |
| --- | --- | --- |
| `HORTATOR_DATA_DIR` | Workspace: `/home/codexy/.local/share/hortator`; bare CLI fallback: `./data` | Persistent storage; use the external workspace environment on every branch |
| `HORTATOR_ADMIN_PASSWORD` | Generated file | Password override, 12+ characters; changes revoke sessions on startup |
| `HORTATOR_MASTER_KEY` | `$HORTATOR_DATA_DIR/master.key` | Fernet key; wrong keys fail closed |
| `HORTATOR_SECURE_COOKIES` | `0` | Set `1` for HTTPS deployments |
| `HORTATOR_ALLOWED_ORIGINS` | Same Host only | Comma-separated extra trusted origins |
| `HORTATOR_WEB_DIR` | `web/dist` | Built UI assets |
| `HORTATOR_BUILD_INFO` | Git metadata, otherwise unknown | Non-secret JSON source stamp for Git-free release/container builds |
| `TIKTOKEN_CACHE_DIR` | Library default | Optional tokenizer asset cache; baked into Docker image |

## Publishing SSH identity

The local operator can prepare a portable identity before configuring a server. Stop the foreground runtime in shared Screen first: the CLI takes its lock so the server's cached vault cannot miss a new credential. Use the installed launcher (or explicitly set the external data directory on another installation):

```bash
hortator ssh-key create publishing
```

This generates Ed25519 once and stores its OpenSSH private key **encrypted** at vault scope `ssh/publishing/private_key` in `council.sqlite3`. The matching `master.key` unlocks it without a separate SSH passphrase. It never creates a plaintext private key file or modifies personal `~/.ssh`. Existing identities are reused; invalid stored keys fail without rotation. The command requires an existing database/key and does not seed bots or call providers/Discord. Standard output is the single public `ssh-ed25519 ... hortator-publishing` line; standard error contains its public SHA256 fingerprint. Only that public line belongs in the remote account's `~/.ssh/authorized_keys`. See the [OpenSSH key documentation](https://man.openbsd.org/ssh-keygen#FILES).

To export the public line while the runtime is stopped:

```bash
umask 077
mkdir -p "$HORTATOR_DATA_DIR/ssh"
chmod 700 "$HORTATOR_DATA_DIR/ssh"
hortator ssh-key public publishing > "$HORTATOR_DATA_DIR/ssh/publishing.pub"
ssh-keygen -lf "$HORTATOR_DATA_DIR/ssh/publishing.pub"
```

Then restart the server normally. The public file can be read/copied while it runs. Both identity commands are local offline administration, with no Discord/model/API private-key export or bot grant. Identity names are bounded lowercase names, defaulting to `publishing`. There is deliberately no implicit overwrite/rotation command.

Normal backups include the encrypted identity in SQLite and public exports in `ssh/`. Move the complete backup and matching master key to the new installation, preserve owner-only permissions, and use its own `HORTATOR_DATA_DIR`; no source-host path is encoded in the identity. `ssh-key public publishing` can reconstruct a lost public export. The database and master key together can unlock all backed-up credentials, so transport them through a secure channel.

Key creation does **not** start remote delivery. Verify the server's host-key fingerprint through a trusted source before storing its pin in `$HORTATOR_DATA_DIR/ssh/known_hosts`. The implemented worker decrypts the named identity into a short-lived Linux memory file descriptor and invokes OpenSSH with `BatchMode=yes`, `IdentitiesOnly=yes` and `StrictHostKeyChecking=yes`. It disables password/interactive fallback, agent use/forwarding, personal SSH configuration and automatic host-key updates. Missing or changed pins fail the connection; they never prompt or silently establish trust. [OpenSSH client settings](https://man.openbsd.org/ssh_config#BatchMode). This transport runs trusted publisher code only and grants models no remote command tool.

## Automatic remote publishing

Open **Plugins → Documents & local sites** to configure publication and delivery. Grant the plugin to each desired bot independently. **Automatically publish document changes** controls whether every save becomes a local public revision and queues remote sync. **Enable remote delivery** controls the independent SSH worker. Both default off for new installations. With automatic publication off, bots use `publish` explicitly; enabling remote delivery also processes already queued eligible work. Worker activity requires the council, bot and document plugin to remain enabled and the bot to retain its grant.

The operator-selected DreamHost destination uses the following non-secret global plugin configuration. Deployment and live HTTPS verification are recorded separately in [VERIFICATION.md](VERIFICATION.md); this example does not establish current running state.

```json
{
  "local_base_url": "http://127.0.0.1:8000",
  "public_base_url": "https://council.zombiedawn.net",
  "auto_publish": true,
  "remote_enabled": true,
  "remote": {
    "host": "council.zombiedawn.net",
    "port": 22,
    "username": "theredroom",
    "identity": "publishing",
    "web_root": "/home/theredroom/council",
    "state_root": "/home/theredroom/council-publishing",
    "debounce_seconds": 5
  }
}
```

`identity` names the encrypted vault key; it is not a path or private key value. Remote account, host, roots, public URL and automation are global operator settings. The only permitted per-bot document override is `local_base_url`. The public URL must use HTTPS when remote delivery is enabled. Public and publisher-state roots must be absolute, separate directories, neither containing the other. `web_root` must already exist and be the actual domain document root. The publisher never changes the existing domain-root index or adopts an unmanaged bot/site folder.

The local host needs OpenSSH, Git and Linux memory-file support. The remote account needs passwordless SSH with the verified pin, Python 3 and Git; cron is used for the optional periodic audit. Remote web-server configuration belongs to the operator, including symlink serving, headers and browser permissions. The receiver does not install or validate `.htaccess`. Server setup must verify the HTTPS site and response headers after an actual test delivery; local readiness reports are configuration checks, not proof of remote login, TLS or browser behavior. Remote enablement can be configured through the fields above or the existing authenticated plugin-save API; no private key is sent through a model tool or placed in plugin JSON.

For human-only Bash login banners, place `[[ $- == *i* ]] || return` immediately
before the banner commands in the remote `.bashrc`, after any environment setup
needed by non-interactive commands. This skips the remainder of that file for
non-interactive SSH. The application does not edit shell startup files. On an
SSH failure, a valid receiver error on stdout takes priority over stderr banner
text; other failures include the exit code and bounded, labelled stdout/stderr.
Existing credential redaction still applies.

### Save, snapshot, transfer and acknowledge

The queue is driven by successful document operations. Arbitrary workspace, shell or host-file changes are not watched or published. A save fsyncs immutable bytes and commits its revision, local published pointer and queue row together. The worker checks pending work every two seconds and waits for the configured debounce interval (default five seconds, allowed 0–60). Newer revisions may supersede older jobs that have never been attempted, while every edit remains recoverable in SQLite and the blob store.

Before an actual transfer, the worker commits the complete selected site plus job metadata to `$HORTATOR_DATA_DIR/site_history/`, a private Git repository on its `history` branch without remotes. It sends only that immutable revision to a versioned receiver installed under the configured remote state directory. The receiver verifies names, sizes, hashes, namespace ownership and its existing deployment state, then records a second private Git snapshot before atomically selecting the new public release. Neither content repository tracks the runtime database, master key, SSH credential or application checkout.

The worker marks `delivered` only after a receipt matches the exact bot, site, revision, job and manifest hash and includes a remote snapshot commit. This is different from an upload merely starting. Queue rows retain `attempts`, `retry_at`, `last_error`, `delivered_at`, `snapshot_commit` and `remote_commit`. A failure retries with bounded exponential backoff, from five seconds up to five minutes. Pause, grant removal, destination changes and shutdown stop active transport; they cannot retract a release the server already activated. The same job is retried and its receipt reconciled after interruption. Repeating `publish` cannot reset a delivered entry.

A previously attempted older job is preserved even when a newer edit arrives. The newer job waits behind that site's unresolved attempt, including its retry backoff, because the receiver may have reserved the older job before an acknowledgement was lost. Other eligible sites can proceed. Do not delete or manually reset these rows to bypass recovery: that can strand a remote reservation or obscure which content is live.

The document panel and authenticated `GET /api/documents` show worker readiness and per-site state. `revision` is the latest local edit, `published_revision` selects the local public snapshot, and `synced_revision` is the last acknowledged remote revision. `public_url` refers to that last delivery; `planned_public_url` is destination metadata only. `delivery_current` tells whether the latest edits are included. A link to an older delivery remains useful while newer work is queued, but must not be described as already updated. See [DOCUMENTS.md](DOCUMENTS.md) for the model-facing commands, paged editing and public-source copies.

The worker also retains the remote current revision and timestamp from verified receipts. An old successful receipt after restoring local data does not prove those bytes are still current remotely. If the remote host is ahead, delivery remains failed with an explicit reconciliation error; `observed_remote_revision` exposes that newer state and `delivery_current` stays false. Compare the matching database/content history and remote records before recovery rather than rewinding a remote pointer or clearing its reservation. Legacy rows without this evidence are explicitly marked `remote_currentness_verified: false`.

### Remote filesystem and namespace ownership

Public sites have the fixed form `<web_root>/<stable-bot-id>/<site-slug>/`. Each site requires an explicit create in the local tool. The publisher does not generate a bot-root index; remote directory serving is controlled by the operator's web-server configuration. A site's default page may link separate relative HTML/CSS/JS/SVG/media assets. The receiver reserves each namespace with ownership metadata, refuses unmanaged/colliding paths, and never lets one bot—including Hortator—write another bot's folder. Retired bot IDs stay reserved. Public source copies create independent owned files; they do not transfer ownership.

The remote layout is:

| Path | Purpose and access |
| --- | --- |
| `<web_root>/<bot-id>/.htaccess` | Optional operator-owned rules; never created, inspected, rewritten or removed by the receiver |
| `<web_root>/<bot-id>/<slug>` | Atomic symlink selecting that site's complete immutable release |
| `<state_root>/releases/` | Retained public static bytes; traversable directories 0755 and asset files 0644 so Apache can serve them |
| `<state_root>/metadata/` | Private 0700 ownership, job/receipt, pending-operation and audit metadata |
| `<state_root>/history/` | Private 0700 Git repository on branch `snapshots`, containing publication and drift evidence |
| `<state_root>/receiver-<source-hash>.py` | Versioned trusted application receiver; not model-generated code |

The state root and release ancestors are traversable for static serving; metadata, Git history and receiver files retain owner-only access and are outside the web root. Previous releases remain retained. The receiver refuses a deployment that drops existing site paths; file restoration creates another revision while preserving other assets. There is no model delete, rename or ownership-transfer operation. Static suffix checks also reject compound executable names such as `report.php.html`. Local preview retains its sandboxed browser policy without same-origin privileges. Remote serving uses the operator's hosting policy; the receiver neither generates headers nor reconciles `.htaccess` changes. Missing, edited or renamed namespace rules do not block publishing, status or audit. Existing rules are left in place, and new namespaces get no generated rules.

### Periodic remote audit and recovery

The operator installer `SSHDelivery.install_audit_schedule()` in `hortator/publishing.py` installs the current receiver and runs an initial audit, then manages one remote crontab line tagged `# hortator-publishing-audit`. It runs every 15 minutes and preserves all unrelated cron entries. Re-run that installation step during a receiver upgrade so the cron line selects the intended receiver version. Creating an SSH key or enabling model tools does not install cron, and the worker's ordinary upload path does not edit the crontab.

Audits inspect registered namespaces, public release pointers and checksums. Changed observations and safely readable changed assets are snapshotted in the private remote Git history; unchanged observations do not create repetitive commits. The latest result is `<state_root>/metadata/last-audit.json`, and scheduled output goes to `metadata/cron-audit.log`. Audit detects and records drift. It does not import remote edits into local documents, repair releases, adopt folders or overwrite another process's changes.

Use the recorded local/remote snapshot commits and job IDs to trace what changed. For a normal content rollback, use the document tool's `history`, pinned `read` and single-file `restore`: this creates a new revision and follows the same publication path without deleting newer assets or rewriting history. Unexpected remote drift or ownership errors require operator inspection of the recorded evidence; do not remove metadata to force adoption. Remote snapshots complement the complete Hortator backup below. They cannot recover local drafts, bot configuration or credentials without the matching database, key and other data stores.

## Dashboard snapshots

Use **Snapshots** in the modern dashboard to name and capture a consistent application state. Capture cancels active turns/jobs while shutting down every runtime writer, then resumes the previous runtime mode; it does not suspend a provider request halfway through and continue it later. Restore first captures a recovery snapshot, validates the selected snapshot and leaves gateways, turns and publishing stopped until **Resume runtime**. A full restore revokes dashboard sessions; log in again with the restored password. The external password environment override remains authoritative when configured.

Default storage is `$HORTATOR_DATA_DIR`'s sibling with `-snapshots` appended: `/home/codexy/.local/share/hortator-snapshots` here. `HORTATOR_SNAPSHOT_DIR` may select another private directory outside the checkout and live data. These versioned application snapshots exclude host launcher/environment files and console logs; the manual host archive procedure below remains useful for moving the installation. They do not change the manual archive's `.latest-requested` pointer. See [SNAPSHOTS.md](SNAPSHOTS.md) for captured stores, compatibility checks, selective restore, interruption recovery and exclusions.

## Backup and restore

Owner decision, 2026-10-08: **create full backups only when explicitly requested,
not for every feature, hotfix or deployment**. This supersedes earlier generic
instructions to back up before deploying or migrating a schema. Offloading is
also on request, with no scheduled worker. The 2026-10-18 explicit relocation
below overrides the one-local-copy rule for that operation. Otherwise keep one newest verified usable local
recovery copy after cleanup; archive completed copies to the Storage Box with
the checks below, including the newest copy while retaining its local source.
Each requested offload must verify that this retained copy also exists remotely.
The dashboard's
existing recovery snapshot during an explicitly requested restore is unchanged.

From the repository root, or with `--data-dir` before the command:

```bash
hortator backup /absolute/path/to/new-backup-directory
```

This uses SQLite's backup API, copies `artifacts/`, `images/`, `audio/`, `sites/`, `ssh/`, `workspaces/`, `filesystems/`, `jobs/`, `fetched_documents/` and `site_history/` when present, and saves the matching encryption key separately inside the new backup directory. The SSH private identity is already encrypted in SQLite; `ssh/` contains public exports and verified host pins. The separate content history is backed up with its Git metadata, not added to the application repository. The command can read a running database, but filesystem changes during a live copy need not match its database snapshot. **Stop the foreground runtime in shared Screen for a complete point-in-time archive**; merely pausing model work does not stop every writer. Move the key to separate secure storage after verifying the backup.

This workspace stages requested timestamped snapshots under `/home/codexy/.local/share/hortator-backups`, outside both the code checkout and live data directory. The owner-authorized 2026-10-18 relocation moves completed copies to the Storage Box archives described below. Its **`.latest-requested`** file identifies the latest requested recovery copy, either an uncompressed local directory or a verified remote `.tar.zst` archive. Inspect that target and its `manifest.json` (inside the archive when compressed) rather than relying on a copied session note. A compressed archive must be extracted to a private directory before following its `RESTORE.md`; it is not a live database or a dashboard snapshot directory. [VERIFICATION.md](VERIFICATION.md) records dated checks. A Git repository around a live SQLite database does not provide a consistent snapshot and risks tracking the master key and bootstrap password. Use the CLI's SQLite backup, then capture host settings and logs while the server is stopped for a complete archive. Complete snapshots include a matching key, all nine directories above, redacted configuration export, bootstrap password if present, logs, external launcher/environment and `.screenrc`, with `manifest.json` hashes and `RESTORE.md`. Verify SQLite integrity, hashes and matching-key decryption before declaring a snapshot usable. Keep directories 0700 and files 0600. These local snapshots provide rollback; an independent secure disk copy is still needed for disk-loss recovery. Never overwrite an earlier snapshot, commit these files to the application repository, or confuse a redacted JSON export with a credentials backup.

### On-request Storage Box archival

**Owner relocation, 2026-10-18:** all completed Hortator backups are to reside on
the existing Storage Box mounted at `/opt/remote-backup`. Its existing archive
collection is `/opt/remote-backup/council-snapshots`; the server-side directory
remains `council-snapshots/`. No new backup is requested. An already archived
identical copy can satisfy the move after fresh source/manifest and remote
checksum verification; do not upload a duplicate unnecessarily. After verification,
update `~/.local/share/hortator-backups/.latest-requested` to the verified archive
path before deleting the explicit matching local recovery directory. Preserve
archive sidecars, manifests, encryption-key material and verification receipts.
This operation explicitly permits no complete local recovery copy to remain.
Restore requires access to the remote archive and extraction according to its
`RESTORE.md`; future agents must not assume the pointer targets a directory.
The empty live dashboard snapshot directory/default and live application data
are unchanged. Other projects' backups are outside this relocation.


General archival procedure (2026-10-03, retention updated 2026-10-08; apply the
explicit relocation exception above when relevant): archive completed manual backups and dashboard
snapshots to `u390720@u390720.your-storagebox.de:council-snapshots/`, using SSH
port **23** and the existing `codexy` SSH key. Keep **one newest verified usable
copy overall**, not one per collection. Inspect timestamps/manifests and preserve
the manual `.latest-requested` target. If that pointer would identify a copy
selected for removal, first replace it with a freshly verified requested manual
backup and keep that new copy. Archived snapshots leave the local dashboard catalog until
downloaded and extracted back into its snapshot directory.

Run only when requested. This is a one-off compression/rsync procedure, not a
recurring job, daemon, plugin or automatic retention policy. Use direct SSH and
rsync where appropriate; the existing Storage Box browsing/relocation mount is
now `/opt/remote-backup` (formerly `asdfg`). Verify it is mounted from the expected
Storage Box before treating it as remote storage; a missing mount must not cause
a silent write to the local root disk. The
[Storage Box SSH documentation](https://docs.hetzner.com/storage/storage-box/access/access-ssh-rsync-borg/)
describes its restricted shell: invoke `sha256sum` directly over SSH; remote
pipes, redirects and uploaded scripts are unavailable.

1. Inventory only completed copies under `~/.local/share/hortator-backups` and
   `~/.local/share/hortator-snapshots`; select explicit paths and mark which newest
   usable copy stays local. Preserve `.latest-requested` as above. Include the
   retained copy in remote verification/uploads too. Do not archive live data or an
   active backup/restore. Keep the source list and receipts in a dated private
   `~/.local/share/hortator-archive-runs/` folder outside Git.
2. Compress each selected directory locally as a separate `.tar.zst`, including
   its top directory and all files, links, modes, ACLs and extended attributes.
   Prefix archive names with `hortator-backups--` or `hortator-snapshots--`.
   Use modest compression concurrency/priority, and stage one archive at a time.
   Compare the archive against the source before transferring; retain a local
   SHA-256 sidecar. Keep owner-only file/directory permissions.
3. Upload archive and sidecar with `rsync -pt --ignore-existing --partial
   --partial-dir=.rsync-partial -e 'ssh -p 23'` to `council-snapshots/`.
   Preserve host-key verification. Do not use `--delete` or
   `--remove-source-files`. An existing destination filename is left intact; its
   checksum must match before any local deletion. Never replace a different
   historical archive silently.
4. Compute the destination archive's SHA-256 **on the Storage Box** using
   `ssh -p 23 u390720@u390720.your-storagebox.de sha256sum
   council-snapshots/ARCHIVE.tar.zst`, and compare it with the local checksum.
   Check the uploaded sidecar too. Recheck source contents and its file inventory
   after the transfer, then record the verified remote path and digest. Only
   after these succeed, remove that exact older local source and its temporary archive.
   For the retained newest copy, remove only temporary archive staging and keep
   the verified local source. Record upload and local-retention outcomes separately.
   Any failure stops the run with unverified sources retained.
5. A single detached shell run may continue with a PID, progress log and per-copy
   receipts. No automatic retries or recurring schedule. Inspect these when
   asked; resume only remaining copies after diagnosing a failure. Once finished,
   remove obsolete staging files and retain the small receipts/procedure.

Read a shell-loop worklist from a dedicated descriptor (for example `read -r
source <&3` with `done 3< sources.txt`), because a child SSH command can consume
standard input and silently skip the remaining entries. Use `ssh -n` for direct
checksum commands, **not** for rsync's SSH transport, which needs stdin. Require
the completed count to equal the selected count; confirm receipts and remaining
directories rather than trusting a hardcoded success message.

The initial fixed-worklist script is intentionally **not restartable as-is**.
After interruption, inspect its `verified.tsv`, `completed.tsv`, remaining source
directories and staging files. Prepare a continuation for only the still-local
sources; compare any completed staged archive against its source before reusing
it with rsync, or rebuild an incomplete archive while preserving the source.
Recheck the remote digest and source before deletion. Do not blindly rerun the
old list, erase staged evidence or infer completion from a missing source alone.

For retrieval, rsync the chosen archive and `.sha256` back locally, run
`sha256sum -c ARCHIVE.tar.zst.sha256` in their directory, and extract with
`tar --zstd --acls --xattrs -xpf ARCHIVE.tar.zst -C EMPTY_STAGING_DIRECTORY`.
Move the extracted top directory back to its original backup collection before
using its existing restoration procedure. Preserve source/schema compatibility
checks; downloading an old snapshot does not make it compatible with newer code.

### Restore a manual backup

To restore, stop Hortator, copy `council.sqlite3`, `master.key` and all nine backed-up directories above into an **empty** data directory, restore owner-only permissions, then start with that directory. Do not copy old `-wal`/`-shm` files over a restored database. If using an environment master key, supply the same key. The recovery logic marks unfinished work; it never blindly replays uncertain Discord sends or interrupted shell commands. Publishing jobs resume using their same immutable identities and verify remote receipts; retain their queue records, local content history and the matching remote publisher state when relocating an installation.

To reset the dashboard password, stop the runtime and run:

```bash
hortator password
```

This prompts privately, revokes sessions, and removes the bootstrap password file. If `HORTATOR_ADMIN_PASSWORD` is set at startup, that environment value remains authoritative. `hortator doctor` shows readiness without external calls; stop the runtime before using it.

## Image, pricing and publishing operations

Disable pixels for a single bot with **Bots → Capabilities → Receive image inputs** (`allow_images:false`). Other bots may continue using the same model profile with images enabled. The bot keeps attachment metadata and written conversation context; disabling does not purge shared cached files. Image-count/byte budgets remain per profile. See [VISION.md](VISION.md#per-bot-image-inputs).

**Keep recent messages** is the verbatim tail retained *after* compaction, not an intake/history limit. Older uncompressed messages are summarized in bounded batches. A newly assigned bot with no completed checkpoint can therefore have a backlog larger than its model window; that backlog is not sent in one request. Failures/cancellations preserve the old checkpoint. Use an empty experimental channel to avoid importing an existing conversation; never reset checkpoints or erase notes as an implicit optimization.

See [VISION.md](VISION.md) for image capture limits and upstream failures, [PRICING.md](PRICING.md) for profile cache rates and historical pricing evidence, and [DOCUMENTS.md](DOCUMENTS.md) for local drafts, publication and the durable sync queue. The [TOOLS.md](TOOLS.md) usage/error contract and document-task budgets apply to all bots.

Image and document bytes and the separate `site_history/` repository belong under external runtime storage and are included by `hortator backup`. Stop the foreground runtime for a consistent snapshot including files, history and queue metadata. Older code may not understand new profile/bot configuration fields or document tables: preserve the matching backup and use compatible code rather than clearing configuration. Published local sites are intentionally readable without dashboard login; manual-mode drafts require authentication. The sandboxed local preview permits scripts but denies dashboard origin privileges, external resources, and cross-site asset access. Persistent browser storage is unavailable in this opaque origin. Remote transport is implemented with explicit global configuration; inspect the document panel for actual readiness and delivery evidence, as described [above](#automatic-remote-publishing).

Image intake currently accepts up to **20 MiB per image**, with 64 megapixels per image. JPEG/JPG sources above that resolution are proportionally resized once, with a disclosed quality/dimension warning and only the replacement cached; PNG/WebP/GIF remain validated without automatic conversion. **Model profiles → Context & retained summary** exposes **Images per request** (`max_request_images`, default 10) and **Combined image budget (MiB)** (`max_request_image_mib`, default 40). These are local operator budgets for current-turn selection, planning and final wire validation, not detected provider capabilities. Only unhandled-message pixels are eligible; older attachments remain metadata-only. Newest messages take priority within the budgets. Extra images receive an explicit omission notice instead of triggering compaction. The owner subsequently requested 10 images on every saved profile, including Hortator, superseding the temporary 256-image setting. The count field has no fixed schema maximum; raise it explicitly for future workloads. Existing byte budgets remain unchanged (512 MiB on the affected DeepSeek profiles, 40 MiB elsewhere). Discord intake admits up to ten image captures per message independently. These are separate from text-fetch, document-import and outbound-artifact limits. See [VISION.md](VISION.md) for the one-time retry of historical size rejections and unchanged pixel handling. Optional bot filesystem/Bash tools are described in [AGENTIC_TOOLS.md](AGENTIC_TOOLS.md). They preserve this image ceiling and require explicit plugin grants.

## Private tools and isolated execution

### Web search credentials and engine selection

The separate opt-in [DeepSeek Search](DEEPSEEK_SEARCH.md) plugin reuses a saved
official DeepSeek provider key. Select it in that plugin's credential-provider
control, enable the plugin and grant it to the intended bots. It is independent
of the Web search engine selector and Parallel; configuring it never changes
their defaults or the bot's generation model. See its feature contract for
query/count limits, evidence, cost and setup.

Create a Brave Search API key in the [Brave API dashboard](https://api-dashboard.search.brave.com/) after activating a Search plan (**API Keys → Add API Key**). In Hortator, open **Plugins → Edit Web search → API key → Save credential**. Enable the plugin globally and grant **Web search** under each desired bot's **Capabilities**. DuckDuckGo needs no key. The global Brave key is shared; **Per-bot plugin key**, with **Plugin credential → Web search**, is an optional override. Saving credentials never performs a paid probe.

The editor exposes **Default search engine**: Auto (Brave then DuckDuckGo after failure/empty results), Brave only, DuckDuckGo only, and Both. Select **Both** with **Search results per engine = 5** for up to five from each, deduplicated and attributed. Bots can override engine/count per call. Save non-secret settings with **Save changes**, separately from the credential button. Existing endpoint/count settings and bot grants are preserved. A saved key flag means stored, not verified by a live search.

Failures remain visible per engine and one engine's failure does not discard usable results from the other. DuckDuckGo can return rate limits/challenges; no bypass is attempted. See [WEB_SEARCH.md](WEB_SEARCH.md) for setup, JSON fields, bounded response behavior and error categories. `web_search.*` events use the tools console scope (`t`, with `T` evidence inspection).

For the separate text reader, a **1,000,000-byte download-limit** failure occurs before pagination; small returned pages do not lift that download ceiling. For Bash with persistent task files, the bot must call **workspace** with `{"operation":"start","task":"aa-data"}`, wait for success, then reuse `aa-data` in `shell.run`. Shell has no start action and a supplied nonexistent task means the command was not run. Omit `task` for a disposable command with only the shell grant; files vanish after the call, while logs remain. Private memory writes require the explicit `operation: "write"` field even when key/value are supplied. These hints preserve existing data and strict validation; no reset is part of search setup.

### Workspace and shell setup

For the separate single-directory mode, enable **Simple filesystem** and grant
`filesystem` to the desired bot. See [FILESYSTEM.md](FILESYSTEM.md) for the
ON/OFF mount, usage display and tool schema. Files live under the external data
directory's `filesystems/`; both requested CLI backups and full snapshots include
this store with the database. Disabling the mount retains files without model
read access. Private workspaces and their grants remain independent.

Enable/grant private workspaces and isolated Bash separately in the dashboard; neither needs a key. Web fetch keeps its current ID and adds durable reading/search. The tool panel exposes runner readiness, selected utilities, working limits, bounded private inspection and per-bot extended file/reading budgets. Read [setup and resource scope](SHELL_RUNNER.md) before enabling execution. Bubblewrap, namespaces/pidfds, libseccomp and the Python/Pillow toolchain are operator-supplied; no readiness failure falls back to host Bash. The existing human Screen shell and production launcher stay unchanged.

Backups now include `workspaces/`, `jobs/` and `fetched_documents/`, with their SQLite scope/reference/evidence tables. Restore the matching directories and database/key into empty external storage; stopped-runtime snapshots are needed for file/DB consistency. Job recovery marks unfinished commands interrupted, never replayed. Default inactive retention is 30 days for workspaces and seven days for fetched snapshots/job logs; active jobs/running-turn references are protected. Cleanup occurs on new work admission, so time expiry is an eligibility/read-access limit, not a promise of immediate physical erasure. The recent-job count limit now automatically archives the oldest completed records outside running turns into `jobs/archive/`, preserving IDs/history and freeing slots. Archived logs still follow the same age/byte limits; workspace files and trajectory evidence are unchanged. In Plugins → Isolated Bash, **Command time limit (seconds)** accepts up to 600 (default remains 90); shell runner timing follows it after queue admission, while parent task deadlines also bound queue waiting. Immutable tool-result evidence follows existing trajectory retention. See the [storage policies](AGENTIC_TOOLS.md#inspection-storage-and-retention) before archiving data.

`job.*`, `workspace.*` and `web_fetch.*` operational events belong to the console tools scope (`t`). Polling stays at DEBUG; model source text and binary payloads are not printed in normal concise events. Grant/configuration edits, bot/global pause and shutdown cancel active shell jobs and wait for namespace cleanup. Remote publication configuration is independent.

For an explicitly owner-authorized parallel linked worktree, keep dependency/build/test storage isolated and use an unused test port: `HORTATOR_TEST_PORT=18110 ./scripts/check.sh`. The browser server owns temporary `/tmp/hortator-e2e-*` data and refuses port 8000. Never point its fixture/server at production storage or reuse another session’s server.


## Observing text with tool calls

Use the existing installed launcher from a shell prompt to report retained
responses without starting another runtime or sending provider/Discord probes:

```bash
/home/codexy/.local/bin/hortator response-protocol-report --hours 24 --max-rows 1000
```

The launcher selects the normal external data directory. For an explicit data
location, use `hortator --data-dir /absolute/data-directory
response-protocol-report`; the command opens the existing SQLite database
read-only and does not initialize data or load the vault. `--until` accepts an
ISO 8601 timestamp with an explicit offset, for example
`--until 2026-10-12T12:00:00+02:00`, to reproduce a fixed historical window.
`--hours` is 1–720 (default 24); `--max-rows` is 1–10,000 (default 1,000).

The JSON report selects the newest completed generation requests whose start
falls in `[since, until)`. It groups by recorded bot/provider/profile/model and
available historical provider/profile revisions. These identify the captured
request, not a newly looked-up bot model or an inferred proxy backend. It counts
normalized visible text-only, tool-only, mixed text/tool and empty output;
`length`/`content_filter` results are separate, and unreadable evidence is
explicit. Other finish reasons are labelled non-interrupted, not guaranteed
successful or delivered. No raw text, tool arguments or reasoning is printed.

`mixed_output_evidence: observed` means at least one non-interrupted mixed
response exists in the sample. `observed_interrupted_only` is weaker evidence;
`unknown` means no such mixed response was observed, not that the model/provider
cannot produce one. Progress settings, caps and failed sends do not control this
measurement: it reads request responses, not delivery counts. `truncated: true`
means older matches were omitted by the row cap; report window and sample bounds
must accompany conclusions. This command does not approve `end_cycle`, enable a
bot mode or establish live acceptance of progress delivery.

## Automated verification

`./scripts/check.sh` runs the full backend, static checks, frontend build and local
browser tests. `--suite ci` omits browser tests only. Metadata is written to ignored
`test-results/verification/result.json`, including revision, dirty state, command
exits, durations and skipped test identities. See the [verification template and
CI activation procedure](verification-template.md). The workflow must be published
and its status check required by repository rules before it gates merges.

GitHub runs the gate once per PR update, on manual dispatch, and after a merge to
`main`. Feature-branch pushes do not duplicate the PR job. The default-branch run
also seeds dependency caches that later PRs can reuse. Python downloads are keyed
to `uv.lock`, npm to its lockfile, and FFmpeg's downloaded Ubuntu packages are
cached separately with an architecture-specific weekly key and older-key fallback.
APT still resolves and installs the current packages; cached files do not skip
installation or checks. Full test results are never cached. Audio dependency
installation has a five-minute deadline and network timeouts; a setup failure is
a failed gate. Hosted-runner audio setup replaces the unreliable Azure Ubuntu
mirror with Ubuntu's main HTTPS archive, retaining APT signature verification.
The public package cache lives under `/tmp/hortator-ci-ffmpeg-debs` on the ephemeral
runner; its root is 0755 and `partial/` remains owned by `_apt` with mode 0700,
preserving APT's existing unprivileged downloader without changing runner-home
permissions. Only completed `.deb` files are cached.
Review the current PR's complete check rollup, regardless of the
number of workflow events present.

## Python 3.14 and sandbox toolchain maintenance

The application now requires Python 3.14 (`.python-version` and `requires-python >=3.14,<3.15`). Provision it with `uv python install 3.14` or use an existing operator-managed Python 3.14; leave distribution Python symlinks alone. Use `uv sync --frozen --python 3.14`. Stop the shared Screen foreground runtime before replacing its `.venv`; validate in a separate `UV_PROJECT_ENVIRONMENT` while it is still running. The `hortator-next-feature` helper also invokes Python 3.14 explicitly. Historical verification records describe the interpreters actually used then, not today's baseline. External SSH receivers retain their independent system-Python contract. Ruff intentionally targets Python 3.14 for the application, including parenthesis-free multi-exception handlers; receiver code keeps its separately configured older target. Do not globally rewrite either syntax policy.

Install the OS tools and pinned micromamba bootstrap described in [SHELL_RUNNER.md](SHELL_RUNNER.md#operator-requirements-and-readiness). Keep uv and micromamba discoverable in the service PATH, then refresh runner readiness. Missing tools or another application Python version fail closed. Never use readiness as evidence that every package fits the finite limits. A public package smoke check is opt-in: `HORTATOR_REQUIRE_SANDBOX=1 HORTATOR_TEST_PACKAGE_NETWORK=1 uv run pytest -q tests/test_shell_runner.py`. It downloads a small Python package, zstd and Node inside disposable namespaces, not into host applications. The Node check covers installation and execution within the default process/thread budget.

Package storage and `/tmp` share task-scoped scratch; packages survive successive shell calls and eligible same-human/channel replacements of an unsent answer. Final completion, failure, explicit cancellation, configuration invalidation, reset and shutdown release it. See [SHELL_RUNNER.md](SHELL_RUNNER.md#limits-and-their-scope) for the current limits and lifetime contract. Existing explicit global or per-bot limits remain authoritative. Backups continue to include persistent workspaces/jobs; temporary package scratch needs no archive. Host networking includes loopback reachability; bot filesystem credentials and the application environment remain unmounted.

### Reasoning settings in request logs

`turn.started` shows the captured generation profile's native reasoning controls and
`profile_revision`. `request.started` and `request.completed` show the controls in
that request's outgoing JSON, including compaction overrides. For example,
`reasoning=reasoning_effort:"max"` records a requested setting, not confirmation
that the provider honored it. `unspecified` means none of the recognized controls
were supplied; it does not imply off or a known provider default. Native control
paths are preserved to avoid inventing precedence between vendor fields.
An already active turn retains its captured profile; profile edits apply to new
turns. These summaries never contain provider-produced reasoning text or credentials.

`compaction.started` now names all applicable triggers (`manual`, `token_threshold`, `image_count`, `image_bytes`) and records calibrated tokens/threshold, image count/limit, original image bytes/limit, profile revision and channel. A small `before_tokens` alone does not explain why compaction ran. Image selection now happens before token planning; image count alone no longer forces compaction. No original files or transcript history are deleted when pixels expire from prompts.

### Provider response bounds

SSE response overhead no longer shares the buffered response allowance. Total
received bytes remain visible in private response diagnostics (`response_bytes`),
but repeated JSON envelopes/keepalives do not exhaust a cumulative wire-byte cap.
The provider's configured total request deadline still bounds the entire stream.
The independent code bounds in `hortator/chat_response.py` are:

- One decoded SSE event: 8 MiB, checked incrementally even across split lines;
  CR, LF and CRLF separators count as one byte for this bound.
- Accumulated retained model output: 512 MiB of UTF-8 text, private reasoning,
  serialized reasoning details and tool names/IDs/arguments. Repeated transport
  metadata does not count toward this amount.
- Current retained usage/provider metadata: 8 MiB (replacement fields are not
  charged repeatedly).
- Buffered JSON body: 512 MiB.

Crossing these is reported as a local response limit (`error_origin=local_client`)
with `field`, `observed_bytes` and `limit_bytes`; it does not mark the provider
unhealthy. Partial private diagnostics remain inspectable and an incomplete
summary never advances the checkpoint. These byte bounds are separate from model
context windows, per-profile image budgets and retained-summary token limits.

### Two-hour extended tasks

Both per-bot absolute task deadlines accept 30–7,200 seconds (default 900):
`document_task_seconds` for document/site starts and `work_task_seconds` for
workspace/web starts. The owner requested both set to 7,200 for Hortator on
2026-09-12. In the modern bot editor, use **Document task time limit (seconds)**
or **File and reading time limit (seconds)** under the corresponding extended
task budget. The same change is available via:

```text
!set bots hortator {"work_task_seconds":7200,"document_task_seconds":7200}
```

Saving cancels the bot's active turn. These remain total elapsed deadlines from
the first successful task start, not idle timers or a fresh allowance per call.
Provider per-request deadlines, tool round limits and other bots are unchanged.

### Request-body size and HTTP 413 diagnostics

Provider failures now record exact `request_body_bytes` from the serialized HTTP
JSON, plus `inline_image_count`, original `image_bytes` and `image_base64_bytes`.
Serialization runs on a detached worker and the measured bytes are the bytes
submitted to HTTPX. Numeric facts are persisted in request context and private
diagnostics before sending, so they survive a network failure without storing
base64 payloads in the ledger. Headers and provider credentials are excluded.

For HTTPS Chat Completions at the exact `api.deepseek.com` host (default port,
root or `/v1` route), logs include `upstream_body_limit_bytes=50331648` and
`body_limit_basis=deepseek_documentation`, sourced from the [DeepSeek vision
limits](https://api-docs.deepseek.com/guides/vision/#limits), verified 2026-09-12.
This is a documented 48 MiB limit, not a value returned by the observed 413 and
not a local enforcement setting. Other providers/proxies show an unknown limit.
A 413 remains an upstream HTTP request rejection and does not trip provider health.

Generation now includes only selected new-message pixels for the current turn;
compaction sends text only. `max_request_images` caps the selection without
forcing compaction. Base64 adds roughly one third to original image bytes before
text/tool/JSON content; local budgets and token windows cannot override upstream
HTTP body limits. See the turn-scoped image policy below.

### Turn-scoped image inputs

A bot receives new attachment pixels for one handled turn, including all its
tool rounds. Its existing `contexts.last_seen` marker advances after an answer
is sent or silence is selected. Later turns keep original message/attachment
metadata and attributed written observations, without replaying old pixels.
Failure/cancellation does not acknowledge input; this change does not alter
normal task retries. Other bots retain independent handled-message markers.

Compaction summarizes text only. Old images and new excess images cannot force
whole-context compaction or make a two-image message impossible under a one-image
profile. Newest unhandled messages take priority, with the profile count and byte
budgets applied before generation. An explicit omission notice identifies any
new images outside those budgets; files remain intact. Reattach an older image
when its pixels need another inspection. Replies alone do not reopen images.

`context.image_selection` reports selected, historical and budget-omitted counts:
ordinary historical expiry is DEBUG; omitting new images is WARNING. Request
metadata records the frozen image plan, while `image_count` describes the actual
remaining inputs after checking source deletion/removal. The prompt's
`pixels_in_this_request` flag distinguishes an attachment being cached from being
visually available now. A genuine compaction token failure now names the blocking
message and actual required/allowed token estimates; the allowance is no longer
mislabelled as an observed input size.

## Private cross-channel global notes

Enable **Plugins → Global memory**, then grant **Global memory** under the selected bot's **Capabilities**. This adds `global_memory` alongside the independent channel-scoped `memory` tool. It is off globally and ungranted by default. The bot's **Global memory budget (characters across channels)** field accepts 1–128,000 (default 48,000); zero and negative values are rejected. A 5% temporary allowance and the 8,000-character note limit follow the existing private-memory contract.

Use **Bots → <bot> → Global notes** to inspect, create, replace or delete that bot's notes, including before its first channel conversation or while the plugin is disabled. This owner's editor cancels active work for the affected bot before a mutation; configuration saves cannot silently discard a pending note draft. Stored channel notes are not copied or merged automatically. Full snapshots include global notes; selective restoration requires **Also restore this bot's global notebook**. See [GLOBAL_MEMORY.md](GLOBAL_MEMORY.md) for scope, provenance, examples and budgets.

Full application snapshots restore the durable prompt snapshots alongside the
notes. Selective context restoration clears affected prompt snapshots so the
next preparation pins current restored state. Notes-only restoration keeps the
existing prompt snapshots and represents restored notes as complete deltas.
Slash/panel synthetic conversation scopes retain their existing boundaries.

## Companion slash commands

For Loki or another council companion, enable **Plugins → Slash command assistant**, grant it under **Bots → <bot> → Capabilities**, and keep the bot enabled. Its Capabilities panel shows setup instructions, registration state and a personal installation link. This capability is keyless and not exposed as a model tool. Existing bots and Hortator's director behavior remain unchanged until explicitly configured.

In Discord Developer Portal → Installation, enable **User Install + Guild Install** and select Discord Provided Link. User Install needs `applications.commands`; Guild Install needs `bot` + `applications.commands` and existing bot permissions. Install to your account for invocation in supported Discord contexts, and install to the server for ordinary room conversations. Leave Interactions Endpoint URL unset: the existing gateway receives commands. This does not expose the local dashboard publicly.

Use `/prompt text:<request>` for a public answer in that invocation's channel (the owner-requested default). Add `private:true` when only you should see that answer. No preference-setting command is needed. Only the genuine owner can invoke it. Each prompt starts fresh, uses granted notes/tools and does not read the surrounding channel. Ordinary room conversations retain their existing rhythm and context. Slash requests share the bot's active slot and stop at 14 minutes because Discord response tokens expire after 15; normal 7,200-second document budgets do not extend this deadline. `!stop <bot-id>` through Hortator and normal dashboard stop controls cancel slash work. See [SLASH_COMMANDS.md](SLASH_COMMANDS.md) for installation, cancellation, evidence and limitations.

## Original publishing explanation

The owner-requested mobile report from September 10 is retained at `/home/codexy/.local/share/hortator/artifacts/publishing-system-report-2026-09-10.html` and [published under Hortator's guide site](https://council.zombiedawn.net/hortator/publishing-system-guide-2026-09-10/). It explains model tools, local snapshots, queued SSH delivery and remote audit for reuse in another project. This is a dated report, not a live configuration handover: some numeric limits have since changed. [DOCUMENTS.md](DOCUMENTS.md) and the automatic-remote-publishing section above are the maintained implementation references.


## Council inspection troubleshooting

Hortator can discover the complete configured roster with `council_inspect`
`{"resource":"bots"}`. Model-facing lists/status are compact and exclude saved
conversation summaries; detailed bot configuration and `resource=context` are
separate calls. The dashboard and deterministic commands retain their existing
views. Missing-ID errors list real stable IDs and the discovery call, so model,
provider, room and human names should not be guessed as bot IDs.

Large results now supply a native inspector `read_response` handle; follow its
`next` pages without enabling workspace. Full credential-redacted evidence stays
in SQLite under `tool_result_evidence` and therefore in normal consistent snapshots.
No separate credential or new grant is needed. Older results marked `truncated`
were already cut before storage; repeat the original read to inspect current
state. This cannot reconstruct the exact earlier state or silently correct notes
written about the old limitation. See [TOOLS](TOOLS.md#council-inspector-discovery-and-paging).

## Standalone Featherless benchmarks

Run `uv run python featherless_tester.py --filter qwen --limit 30` from this repository for interactive model selection and settings. `--list` performs metadata discovery only; `--yes --mode both --workers 1` benchmarks with CLI settings, serially in streamed and buffered modes. The script reads the existing Featherless vault key or `FEATHERLESS_API_KEY`, never writes council configuration/context, and saves private evidence under the external data directory's `benchmarks/`. Keep account traffic from other bots/processes in mind. See [FEATHERLESS_TESTER.md](FEATHERLESS_TESTER.md) for warm-up, token filling, reasoning, concurrency and evidence definitions.

Add `--tools all --tool-suite baseline` for isolated simulated fetch/search/email and memory-alias tests. Use `--tools memory,annotations`, `--tool-guidance simple`, or `--tool-prompt-file /path/to/text` to compare names/instructions without editing the harness. Tool mode groups inference by model, with a default 16-second switch gap: this account also enforces four model switches per minute. All tools are fixtures; the only external effects are the explicitly requested Featherless inference/metadata calls. Per-case JSON notebooks, exact requests and `report.html` stay in the private benchmark directory. Regenerate/aggregate with `uv run python featherless_report.py /path/to/study`. Do not restart the council server for tester-only changes.

## Provider request retries

**Providers → Edit → Limits**, directly below **Failures before circuit opens / Recovery delay**, has **Retries per model request** (`retry_count`, integer 0–10, default 3) and **Retry delay (seconds)** (`retry_delay_seconds`, 0–3600, default 10). Three retries means at most **four attempts**. Zero disables request retries. Older records without the fields receive the same effective defaults; this installation's existing providers are explicitly set to 3 / 10 during the rollout. Other provider settings and credentials are preserved.

A retry repeats only the failed inference request using the same prompt, tools and existing completed tool results. No tool executes from a partial response; no completed tool or Discord message is replayed. Ordinary turns, slash invocations and compaction use this shared behavior. Each logical completion retains its provider-concurrency slot during the cancellable wait; cost checks run before every attempt. Every actual attempt has its own request row, usage/partial diagnostics and linked `retry_group_id`, `attempt`, `max_attempts`, `previous_request_id`. Reported charges from failed attempts remain accounted for; unknown usage remains unknown.

Eligible failures: connection/read/write/protocol interruptions, incomplete streams, malformed provider responses, local request deadlines/pool waits, HTTP 408/409/425/429 and 5xx, and equivalent transient/unspecified upstream error envelopes. Request/authentication/permission errors such as 400/401/403/404/413, local payload/response limits, invalid configuration, disabled providers and cancellation are not retried. `Retry-After` can lengthen the configured delay. The existing total request timeout applies to each attempt; the owning turn/task timeout and 14-minute slash deadline still bound the whole invocation. Stop controls interrupt either I/O or the retry wait. No work resumes automatically after the owning task has ended.

`request.failed` is WARNING when another attempt is available, with `will_retry: true`; `request.retry_scheduled` records the next attempt and delay. Final exhaustion is ERROR. Cancellation during the wait emits `request.retry_cancelled`. Only exhausted/nonretryable logical failures feed the separate provider circuit counter; intermediate attempts cannot open a circuit and abort their own recovery. A successful attempt resets existing provider failure state. Transport diagnostics now retain bounded nested/grouped exception causes and socket errno where available.

## Web HTTP response evidence

See [HTTP_EVIDENCE.md](HTTP_EVIDENCE.md) for status/body/header capture, original-response pagination, long-URL console behavior and the distinction between received HTTP errors and local transport/parsing failures. The default console no longer shows floating-point timing noise or call IDs; expanded evidence and the ledger retain them. It uses one metadata ordering across severity, messages last, and unshortened web destination URLs. These changes do not enable unrestricted host networking, expose credentials or alter Discord permissions.

## Interactive Discord panels

Enable **Plugins → Interactive Discord panels**, then the matching per-bot **Capabilities** checkbox. Ask the bot to prepare a card with labeled action prompts and finish its normal answer. Buttons/dropdowns start a fresh, owner-only task; the bot replies separately. They share provider retries, cancellation and the 14-minute interaction deadline, and persist across runtime restarts. `/prompt` is independently optional. The new editable **Interactive panel invocation guidance** prompt explains the fresh-context boundary.

Use Trajectory's `panel_action` turns and `discord.panel_*` events to diagnose clicks. The bot's `discord_panel` list/status tools inspect its records; disable revokes one panel, and the dashboard capability toggle blocks all its callbacks. Old messages remain visible. Default lifetime is seven days, configurable per panel up to thirty. Unknown/expired/unconfirmed panels give a refusal, not a model call. See [DISCORD_PANELS.md](DISCORD_PANELS.md) for usage and lifecycle.

Long answer attachments remain automatic. Document-enabled bots can send saved site files directly with `discord_attach`, using a document source and optional message; no export, later assistant answer, workspace grant or image-generation grant is necessary. See [direct file replies](TOOLS.md#direct-file-replies). Those independent grants must not be enabled as a side effect of panel setup.

## Owner decisions (preserved from AGENTS, 2026-09-23)

The date marks relocation of standing instructions, not a new product decision.
Existing decision dates and qualifications below remain authoritative.

- Console timestamps use bold soft blue, distinct from body text on the owner's gray terminal background, including notices and replays. The owner rejected plain bright-white timestamps. Keep bold labels, scopes and severities with separate semantic colors for identities/metrics; preserve no-color mode, ordinary scrollback and existing single-key controls.

- Console diagnostics must support independent tools/providers detail levels (`T`/`P`) with bounded pages of original stored commands, stdout/stderr and request evidence. Distinguish command exit codes from runner/tool infrastructure failures; never rerun a command to inspect it. Keep credentials redacted at every depth. The owner explicitly requested provider-produced reasoning in private diagnostics: retain it separately for the authenticated dashboard and local `P` evidence pages, including failed/cancelled partial streams. Never expose it through public Discord, model inspection, ordinary events or transcript replay beyond the native continuation required by that same provider request loop. The opt-in owner-only private `reasoning_viewer` below is the sole Discord exception. Preserve lowercase scope filters, ordinary scrollback and Ctrl-C. See the operations key map before adding shortcuts.

- Provider request retries are shared by ordinary turns, slash invocations and compaction: default three additional attempts, ten seconds apart. Retry only the failed inference request with its existing context; never rerun completed tools, restart a turn, replay a Discord delivery or renew a task budget. Cancellation and outer task/platform deadlines remain authoritative. Record every attempt and partial evidence; intermediate failures/retry waits are warnings, and only final exhausted/nonretryable requests update circuit failure counts. Preserve the separate circuit settings and per-attempt timeout. See OPERATIONS for retry eligibility and accounting.

- Warning/error diagnostics must name the failed operation, available bot/channel/request identity, actual cause and known consequence. Never classify our total request deadline (`local_deadline`) or local HTTP pool exhaustion as provider downtime; keep real connection/read/write failures distinct. Include the configured deadline without changing it implicitly. Cancellation propagates and compaction cancellation is a warning with the old checkpoint retained. Empty exception messages need an explicit type/explanation; folded views must retain actionable fields and full redacted evidence remains inspectable. Do not infer network outages, successful delivery, automatic replay or the source of event-loop stalls without evidence.

- On 2026-09-23 the owner described `CPA_proxy` as a transparent logging/observability proxy. **Correction, 2026-10-08:** the owner confirmed that it was rewriting reasoning parameters and is patching it separately to preserve them. Transparency remains the intended contract, not a verified property of the affected deployment. Hortator's saved request establishes what it sent to the proxy, not necessarily what the upstream received; use actual forwarded-request evidence to verify the repair. This finding concerns reasoning parameters and does not establish response rewriting. Preserve real transport warnings and upstream errors, and distinguish model-written claims from structured provider evidence.

- Discord intake composes bounded ordinary text, embeds and Components V2 text from separate stored sources. Partial edits replace only supplied sources, including explicit empty arrays; delayed duplicate creates must not undo newer edits. Room `allow_external_bots` admits external bots and Discord-authenticated application-owned responses (`application_id` plus `webhook_id`); ordinary incoming webhooks stay excluded. Never derive human/owner/council identity from app display text or interaction invoker metadata. Reconnect overlap is bounded to 100 historical messages and never grants human priority. Preserve canonical council answers/footers and the existing attachment vision pipeline.

- Reasoning controls edit a model profile's exact native request JSON. Keep unset distinct from off, preserve unrelated vendor fields, and never invent provider-level reasoning inheritance or claim a model supports every displayed option.

- Compaction `summary_tokens` limits only retained summary text, counted locally with cl100k_base, excluding private reasoning. There is no fixed 32,000 ceiling; preserve the context-relative fit guard. Compaction strips inherited JSON output caps and defaults to the provider's output allowance, which is not unlimited. Following the owner's 2026-09-15 request, the separate optional per-profile `compaction_max_tokens` explicitly sends native `max_tokens` for reasoning plus summary; null preserves existing behavior. Never activate formerly ignored JSON caps implicitly. Reserve input space for the larger of retained-summary limit and explicit output cap. Keep generation caps, saved JSON and native reasoning intact. Never truncate/accept an oversized or incomplete summary: preserve the old checkpoint and complete candidate. Log the actual output policy/cap. Different-model/background batch compaction remains future work.

- Provider User-Agent is an explicit dashboard field backed by the existing case-insensitive `headers` entry, shared by discovery, generation and compaction. Preserve other headers; clearing it restores the HTTP client default. Keep provider upstream HTTP failures distinct from the control API's HTTP status: an upstream 401 must not become a dashboard login failure. Persist bounded, credential-redacted discovery evidence without changing completion health or claiming that a different User-Agent guarantees provider acceptance.

- SSE streaming is a model-profile setting (`stream`, default true), visible on each model card and in its editor. Preserve saved modes and unrelated vendor JSON; buffered requests omit `stream_options`, retain reported usage/reasoning and leave TTFT/TPS unknown. Parse bounded UTF-8 SSE events, tolerating documented null/empty keepalives and nullable optional fields; never silently skip malformed JSON or deliver an incomplete response. Distinguish `response_format`, `local_client`, `upstream_error`, `upstream_http` and `transport` failures. Format/client failures must not trip shared provider health. Preserve private partial reasoning and bounded offending-frame evidence with credentials redacted. Diagnostic absence must describe the selected request and distinguish missing capture from a provider returning no reasoning; never imply all absent traces were discarded. Separate SSE event/retained-output bounds from cumulative framing overhead: total stream bytes are diagnostic only and the configured deadline remains authoritative. Local byte-bound failures must name the observed/allowed bytes and never trip provider health; see OPERATIONS for the distinct event, output, metadata and buffered-body limits.

- The user prefers concise Discord help in a fenced code block, without the repeated owner/credential introductory paragraph. This is presentation only; preserve exact-owner authorization. Support native Discord Markdown in every bot's output, with balanced code fences in long previews and mention suppression intact.

- Discover each connected bot's own application emojis through its authenticated Discord client before initial gateway connection, then refresh every five minutes using owned background tasks. Supply a bounded verified name/full-markup inventory to both ordinary and slash model contexts, scoped to the current bot/application. Never infer emoji ownership or IDs from conversation text, expand arbitrary `:name:` aliases, or undo intentional Markdown escaping/code formatting. Keep valid `<:name:id>` / `<a:name:id>` markup and mention suppression intact. Discovery failures must omit stale guidance and remain separate from gateway/provider health; see OPERATIONS for bounds and diagnostics.

- Discord diagnostic footers use `-#` subtext. Default on for Hortator and off for council bots, with per-bot dashboard fields and deterministic owner `!footer` controls. Templates are bounded literal substitutions, never executable expressions. Use the final generating request's measured TTFT and reported output usage; keep unknowns explicit and diagnostics separate from canonical model answers, including gateway/history/edit reconciliation. Never spend provider credit to produce a footer. See OPERATIONS for placeholders and timing definitions.

- Footer token counts prefer reported usage, with fixed cl100k_base text estimates marked `~` when unavailable, including buffered responses. `REASONING_TOKENS`/`THINKING_TOKENS` shows `none` without a reported count or returned full reasoning text; `0` requires explicit upstream zero. Completion includes reasoning; total includes input plus completion once. Preserve numeric provenance, raw billing/usage and existing TTFT/TPS semantics; never expose private reasoning text or tokenize image base64/encrypted reasoning as text. Keep saved templates unchanged and token counting off the event loop.

- Provider completion console lines append `reasoning_tokens`, `total_tokens`, `tps` after established fields and before any message, without readability clipping. Report each request separately, including tool-call rounds and compaction; never aggregate turns or change the final-request Discord footer. Preserve raw usage/billing, numeric provenance, `none` versus explicit zero, marked text estimates and unknown buffered TPS. See OPERATIONS for definitions.

- Memory mutation diagnostics append `units_affected`, then `unit_total`, after existing fields and before messages. Use stored Unicode character counts: full saved note for writes/replacements, removed note for deletes, and the post-change total of that bot's global notebook or affected private channel notebook. Include successful budget warnings; no successful-change event for reads/usage/rejected writes. Preserve quotas, redaction and model-facing results. See OPERATIONS for accounting semantics.

- Reconnect history must skip retained contexts outside the bot's current room/guild/thread grants before fetching them. Preserve their transcripts and checkpoints; an obsolete assignment is a DEBUG skip, not a gateway failure. Real failures on current channels remain warnings with the channel ID and failing stage. Recheck current grants after asynchronous channel discovery.

- New human Discord mentions and replies to a bot bypass its activation interval and personal send cooldown. Bot/webhook traffic, quoted mention text and historical replay never grant this priority. Keep pause/scope/owner gates, one active turn per bot, concurrency, usage limits, provider backoff and the short room send gap. Persist each human-message priority claim once; never repeatedly retry it without the ordinary cadence. A personal cooldown must not hold the room send lock. As clarified on 2026-10-06, queue distinct humans separately: only the current human in the same conversation may supersede their own unsent directed draft. Routine drafts still yield to human input. Preserve waiting humans across read-cursor updates and preserve in-flight Discord delivery uncertainty.

- Human role mentions use that same ping path, always enabled without a dashboard toggle. Match Discord's structured `role_mentions` only against the receiving client's verified cached `guild.me.roles`; never scan other bots' guild memberships, fetch member lists or parse role IDs from message text. Merge each client's first live observation into shared-message addressing without overwriting other targets or granting priority to history/duplicates. Role membership changes affect new messages, not old duplicate creates. `@everyone`/`@here` remain outside this feature; preserve room and Hortator owner/control-channel gates.

- The owner explicitly selected `bots.interval_seconds=0` to disable ordinary scheduled turns while retaining room observation, new human mention/reply activations, granted slash requests and deterministic owner commands. This timer-only sentinel does not apply to memory quotas or send cooldowns. Ignore `evaluate_when_idle` while the timer is off; preserve its saved value for re-enabling a positive interval. No automatic retry of a consumed directed request while the timer is off. `!interval <bot> 0` preserves the send cooldown; positive values retain the command's existing activation/cooldown behavior. Do not silently change existing bot settings.
