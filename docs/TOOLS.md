# Tool discovery, repair and task budgets

Experimental [Frenchy TTS](FRENCHY_TTS.md) extends voice generation with saved
clones, one-shot references and prepared native voice notes. Its separate grant
does not change the standard TTS tool or ordinary text-answer protocol.

This is a deliberate model compatibility contract for **every built-in and future plugin**, including `council_silence` and optional `discord_attach`. Keep it when changing validators or tool schemas. Small models should receive enough information to repair a call in one attempt instead of spending successive rounds discovering one missing field at a time.

Built-in memory, inspection, fetched-document, workspace, shell and document-site results present known timestamp metadata in the council's configured timezone, with explicit offsets. Raw content, commands, schemas, old notes and embedded request/response evidence remain original. Model clock and compaction instructions explain how to normalize old UTC references without changing their instant. [CONCURRENCY.md](CONCURRENCY.md) also defines required TaskGroup ownership and cancellation for tool implementations.

The separate [Simple filesystem](FILESYSTEM.md) keeps this same tool contract.
Its mount is automatically used by no-task Bash while enabled; the legacy
workspace prerequisite below applies to explicitly named Private tasks.

## Discovery without side effects

Calling an available tool with `{}` returns `usage_only: true`, `executed: false`, the complete parameter schema, named-field convention and a concrete example. The explicit exception is `end_cycle`: `{}` executes confirmation and ends the cycle; it never requests help. Discovery does not invoke the handler, resolve its credential or perform its action. Authorization still applies: discovery cannot expose a disabled or ungranted tool. Empty calls consume the ordinary round/call budget so discovery cannot create an unbounded loop.

The model receives this instruction in its shared runtime prompt and each advertised tool explicitly permits the empty help call. A plugin supplies its real action schema to the registry; the common wrapper adds discovery. Do not make each plugin implement a conflicting help convention.

## Private memory allowance and repair

The built-in `memory` tool receives the bot's `memory_char_limit` (1–128,000,
default 48,000) per channel. Empty-call help, error usage and refreshed prompt
guidance show actual used/remaining characters. The advertised tool description
stays stable as usage changes and points to that current guidance. `read`,
`write` and `delete` results contain a
`budget` object with `limit_chars`, `used_chars`, `remaining_chars`, `grace_chars`,
`hard_limit_chars`, `over_budget_chars`, `must_consolidate` and `note_limit_chars`.
The fresh `memory_budget` prompt layer follows the conversation and current tool
exchanges. Channel notes remain before history as a durable pinned snapshot;
the preceding `memory_delta` tail layer supplies complete saved replacements and
deletions since that snapshot. Writes still persist immediately and tool reads
return current notes. Global memory follows the same separation with its own
notes, budget and grants. Counters embedded in a pinned note wrapper are
historical; current budget guidance and `{}` help report current usage.

Delta entries replace the whole note at `note.key` or mark a deleted `key` absent;
all unchanged snapshot entries remain. Guidance is present even for an empty
snapshot or change list. Active note wrappers containing `{{NOTES}}` require
enabled, nonempty delta guidance containing `{{MEMORY_DELTA}}`; invalid guidance
fails before inference. Disabled/empty note wrappers or wrappers omitting notes
receive no hidden delta. Successful compaction, reset or relevant note-configuration
changes rebuild snapshots; ordinary context fitting retains complete deltas.
See [the editable prompt contract](PROMPTS.md#pinned-notes-and-saved-changes).

`read` optionally accepts a `key` to select exactly one note; unmatched keys
return an empty notes list without changing aggregate budget accounting. Both
channel and global memory save model replies exceeding 30,000 serialized Unicode
characters intact and return a first page of up to 6,000 source characters. Follow `next_tool`
with the returned `next` arguments until null. Both tools now advertise native
`read_result` for saved evidence, retaining the original bot/channel/turn and
transitive source-grant checks. JSON may span pages; `range` and `total_chars`
identify exactly what was read. Later note edits do not change the saved reply.
See [the complete memory paging contract](GLOBAL_MEMORY.md).

Small overshoots may use a 5% allowance, rounded down. At 48,128/48,000, the
write is saved and returns `warning`; it is not a tool failure. While over
budget, only deletion or a replacement that reduces total usage succeeds.
Consolidation may proceed across multiple keys. At the default, a new write
above 50,400 is rejected without mutation. No turn/time reset renews headroom.
The next prompt keeps the warning visible even if an earlier tool exchange is
omitted from the working set. Individual notes still allow at most 8,000
characters; this feature does not add a per-note overshoot or token allowance.

Do not remove this guidance to shorten schemas without an equivalent means for
the model to see current usage. Models cannot reliably count output characters;
the allowance and explicit feedback avoid needless failed rounds. Zero and
negative budgets are invalid. Disable the memory plugin to stop its tool and
automatic note injection; existing notes remain owner-inspectable.

## Council inspector discovery and paging

Start with `council_inspect {"resource":"bots"}`. It returns the compact configured
roster: stable bot IDs, display names, role/enabled state, Discord application ID,
room IDs/names/channels and assigned profile/model/provider. It does not enumerate
human server members. Room names, model slugs and provider IDs are not bot IDs.
Use an exact returned bot ID with `{"resource":"bots","id":"ada"}` for its
configuration; use `{"resource":"context","id":"ada"}` (optionally channel_id)
for saved conversation state. `status` is a compact overview; other named resources
retain their explicit inspection functions. The dashboard/API responses are independent.

Large inspection results are stored completely after credential redaction, with
a `result_id` and `read_response` call instead of a chopped JSON prefix. Pass that
call directly to **council_inspect**, for example
`{"resource":"read_result","result_id":"<returned-id>","offset":0,"length":6000}`.
Offsets/lengths count Unicode characters; length is 1–18,000. Follow the returned
`next` until null; JSON may span pages. The inspector's own grant is sufficient;
workspace is not a prerequisite. Rereads enforce original bot/channel/turn scope
and every source tool's current grant, including when a page is read again.
Working-set omission retains a native inspector reread handle.

Missing IDs return actual available stable IDs (first 20 for a large inventory)
and the resource-list call along with full usage. Do not guess aliases or retry
the same nonexistent ID. Installation does not rewrite historical notes or repair
the contents of results that older code already discarded.

## Complete validation feedback

Each rejection retains its own full validation report and result ID in stored
evidence. When a whole batch is refused, future model requests include one
copy of each distinct inline `usage` object per assistant response. Matching
reports point to the first result via `usage_from_result_id` when this saves
space, keeping their own call IDs, execution status and errors. Different
examples remain separate.
Ordinary validation and discovery replies are unchanged. The usual
[working-set limits](AGENTIC_TOOLS.md) can still page a report or omit a
completed exchange. Read saved JSON using the original result ID when needed.

For parseable JSON, validation collects all detectable schema errors: missing required fields, wrong types, unknown fields, bounds and conditional operation requirements. The response contains all error paths/rules/messages and full usage with an example for the requested valid operation. Named JSON fields have **no positional order**. Strings are not silently converted into numbers, and a malformed call never partially invokes the handler.

Type errors also carry `expected_types`, an array copied from the schema's type
constraint. The console uses recognized JSON Schema type names for concise
diagnostics without quoting rejected values. Complete messages and usage remain
in structured feedback; see the [console contract](HTTP_EVIDENCE.md#console-contract).

Fields forbidden by an operation's conditional schema are reported at their
actual path with rule `forbidden`, naming the operation and instructing removal.
For example, a memory `read` with `length` reports `$.length` rather than the
validator's opaque “False schema” message. The complete usage still explains
that `length` belongs to `read_result`. This only improves feedback: invalid
arguments are neither silently discarded nor translated into another call.

Malformed JSON returns its syntax error and full usage together. Duplicate keys and non-JSON numbers such as NaN/Infinity are rejected. Field validation cannot reliably examine an unparseable document; the response explains that limitation. Handler failures also include usage, but an external failure cannot imply that no side effect occurred. Credentials are redacted before feedback reaches the model or ledger.

Attachment preparation collects schema, reply-target and artifact-reference problems together. The terminal `council_silence` call must be alone in its batch; mixed terminal/plugin batches or batches exceeding the call limit execute nothing and return repair information. Duplicate call IDs fail the turn because results cannot be associated unambiguously. Providers and plugins can still reject semantically invalid values or fail externally; this design gives the model complete available feedback, not a guarantee that its next attempt succeeds.

Plugin authors must express all independently checkable argument requirements in JSON Schema, including operation-specific `if`/`then` requirements. When checks require runtime state, aggregate independent failures where practical. Preserve the central validation path rather than adding first-error parsers or coercion. Put examples on unusual constrained fields; generated examples are illustrative and do not invent valid account/resource IDs. Tools installed through Python entry points are trusted host code, not a process sandbox.

Schemas may supply complete top-level `examples`. Shared usage selects a schema-valid example matching the requested operation, falling back to generated examples when none matches. Lead unusual tool descriptions with the common complete call, rather than waiting for the model's first failure. Private memory uses `{"operation":"write","key":"topic","value":"Concise note"}`, `{"operation":"read"}` or `{"operation":"delete","key":"topic"}`. Its operation is mandatory; key/value alone never implies a write. Missing-operation feedback includes a complete write example. Existing notes and the historically optional empty write value remain unchanged.

`web_search` supports `{"query":"topic","engine":"both","count":5}` as well as query-only Auto, explicit Brave and keyless DuckDuckGo. Its engine status/provenance distinguish partial recovery from total failure; all-engine failures retain full usage. See [WEB_SEARCH.md](WEB_SEARCH.md) for limits and examples. A `web_fetch` download-limit error remains distinct from the size of a returned text page.

Shell execution with `task` requires an existing persistent workspace: first call **workspace** with `{"operation":"start","task":"your-task"}`, wait for success, then reuse its task in `shell.run`. The shell tool has no start operation and never creates a workspace implicitly. Missing-task errors name this exact prerequisite. Omit `task` for a disposable command requiring only shell; files vanish when the call ends and job logs remain. See [shell storage modes](SHELL_RUNNER.md#disposable-commands-and-persistent-tasks). Existing budget and isolation checks still apply.

## Supersession and interrupted action receipts

For ordinary `narrate` and `progress` cycles, newer directed input that qualifies
under the existing attention rules stops further work at the next safe boundary:
before a new model round, after obtaining a provider slot and before each retry,
after inference returns a tool batch, and before each unstarted call. Idle provider
retry backoff checks for supersession at most every 250 ms; current work still
honors the configured retry delay. An in-flight
provider attempt or tool is allowed to settle. A same-human follow-up in the same
conversation can supersede that human's unsent answer; another human/conversation
waits under the existing rules. Final answer delivery retains its existing
suppression and in-flight-send behavior. Slash/panel invocations and `end_cycle`
retain their existing behavior. Already-started compaction finishes its reusable
history preparation and checkpoint before ordinary generation yields; new input
does not invalidate that older history. Explicit operator cancellation is unchanged.

`turn.superseded` records the boundary, replacement message IDs and remaining
unstarted call count. The operator's full turn/request detail retains the private
notice and `context.action_receipts` source IDs for inspection. This is
cancellation, not a provider fault. Accepted
background jobs retain their independent ownership and are released once by the
existing finalizer; supersession neither cancels nor resubmits them.

Cancellation is not rollback. Before an ordinary tool dispatch, a synchronous
journal records small outcome metadata; a returned result updates it. The next
ordinary cycle in that bot/channel may receive a private summary of settled
cancelled, failed or interrupted work. Memory `saved`/`deleted` outcomes require
matching confirmation. `returned` means only a tool returned without an explicit
failure; `refused` means explicit no execution; `error` and `unknown` do not prove
whether side effects occurred. A crash between dispatch and confirmation remains
unknown. The summary never replays an action or makes old job/result IDs readable.

No note values, shell commands/output, URLs, provider reasoning or old answers are
copied into this journal. Known-credential redaction and current tool grants apply.
The notice is bounded to 12,000 characters, 32 source cycles and 32 detailed entries
per source cycle, with omission metadata. It must also fit the actual request's
token budget. Selection rechecks grants each round; unchanged pending entries remain stable through follow-ups;
it is not transcript, compaction input or an Engram update. Recovery reasoning
remains separately masked in request evidence.

Only entries actually included in the final request are acknowledged after a
confirmed final reply or intentional silence; optional progress does not count.
Entries omitted for capacity or grants remain pending. A successful current cycle
discards its own pending journal. Startup recovery preserves interrupted records;
clean slate and context-selective restore clear only the selected bot/channel.
Full database snapshots include the journal. Pending metadata can accumulate
until acknowledged, just like the full ledger; the bounded notice is not an
exhaustive history API or an exactly-once execution guarantee. Optional journal
failures are logged and never replace the original action/cancellation outcome.

## Normal and extended turns

The existing `tts` plugin supports `{"operation":"voices"}` for authenticated
Mistral voice discovery and `{"text":"Hello","voice":"<returned-id>"}` for a
single generation. Existing text-only calls use the saved default. Credentials
stay in the registry; other providers explicitly report unsupported discovery.
See [TTS](TTS.md) for pagination, configuration and response handling.

Models send text-only final answers as ordinary OpenAI assistant `content` (a
string or ordered text parts). File replies can instead finish through the native
[`discord_attach` action](#direct-file-replies), with an optional public message.
This terminal attachment action works in every response mode without a separate
assistant answer or `end_cycle`. The protocol rules below describe ordinary
text answers and nonterminal work batches. There is **no `council_speak` tool**; the `end_cycle`
terminal tool exists only for bots in that mode. In `narrate` and `progress` a
text-only response ends the turn; tool-only responses execute the batch and
continue inference with results. Text describing an action never manufactures a
missing tool call. The per-bot `response_protocol` controls completed responses
that contain both ordinary text and genuine action `tool_calls`:

| Mode | Text accompanying action calls | Tool work and final answer |
| --- | --- | --- |
| `narrate` (default) | Withheld from Discord, as before #103 | Execute the calls, read results, then produce the ordinary final answer |
| `progress` (operator opt-in) | Best-effort progress before the batch, within the per-turn attempt cap | Execute the calls even if optional progress cannot be delivered; final answer remains separate |
| `end_cycle` (operator opt-in) | Narration is withheld, counts one strike, and its actions run once; no answer draft is created | Finish from the results with text + `end_cycle`; real answer drafts remain immutable |

**`end_cycle` mode.** The normal finish is ordinary assistant answer text plus
`end_cycle {}` in the same response. The text-only answer never goes inside end_cycle arguments.
`end_cycle {}` executes a terminal decision; it is **not** an empty-call usage
query. After work, the runtime publishes immediately, finalizes from completed
tool results, confirms an existing answer draft, or permits one first answer
after an accepted finish call. None of these final phases returns to work.

- *Text + valid `end_cycle`*: publish through the ordinary final path (footer,
  Engram commit, prepared files/panels, reasoning button) and end the cycle.
- *Tool-only actions*: execute and return results as usual; no strike. The normal
  work-round and task-time budgets remain in force.
- *Narration with action calls, without `end_cycle`*: withhold the narration,
  execute the actions once and count one strike. **Do not create an answer
  draft.** Remove action tools; if strikes remain, the model receives the results
  and can return final answer text plus `end_cycle {}`. It cannot perform new work
  or replay the actions. A valid bare `end_cycle` also permits the bounded first-
  answer path below because there is no frozen draft.
  Error and usage-only receipts also reach finalization, so its first answer can
  report what failed or remained undone. This does not retry those actions or
  relax the stop on a failed companion inside an actual `end_cycle` batch.
- *Real answer with a missing or invalid finish*: a text-only reply missing
  `end_cycle`, or answer text accompanying a recoverable failed `end_cycle`
  batch, is retained with its source request. Count one strike and remove all
  action tools. Eligible actions already performed are not replayed. Only
  `end_cycle` and, when allowed, `council_silence` remain. The private notice says
  the exact answer draft is saved and asks for `end_cycle {}` without rewriting.
- *Draft confirmation*: a valid `end_cycle` publishes the frozen original.
  Additional answer text or an Engram in the confirming response cannot replace
  the saved source. A bad confirmation counts another strike; action calls are
  refused, and successful prior actions remain completed. There is no automatic
  regeneration, batch replay, or fresh work budget.
- *Strike limit*: the stored `narration_strikes` field now means the maximum
  failed protocol responses, including failed confirmations (1–5, default 2).
  Reaching it stops the cycle immediately. Thus 2 allows one failure followed
  by one finalization chance; 1 stops at the first failure. No extra attempt is
  added beyond the configured failure limit. A valid finish before the first
  answer is a supported order, not a failed response.
- *Finish before the first answer*: a valid `end_cycle {}` without ordinary
  answer text or a frozen draft permits exactly **one tool-free model request**
  for the first public answer. This is legal and consumes no strike, even when
  the strike limit is 1. Permitted companions execute once before this request;
  their actual receipts remain available. Any companion failure stops the cycle.
  The extra request must return ordinary answer text only: any tool call
  (including another `end_cycle`), empty text or incomplete provider output ends
  the cycle without another request. Private reasoning is never an answer
  source. This path is also valid during finalization after narration when no
  answer draft exists. It cannot regenerate or replace an existing draft, reopen
  action tools, replay writes or create a loop.
- *Companions*: during normal work, `end_cycle` may accompany only
  `memory`/`global_memory` writes and `discord_attach`, executed once before
  publication. A failed memory companion stops the cycle without publishing a
  possibly false success claim. A `discord_attach` source/validation failure
  instead returns repair feedback within the remaining ordinary work budget. Successful companions stay committed, with evidence;
  failed ones are not queued for replay. Reads/search/fetch/shell are not finish
  companions. During draft confirmation, no action companions are allowed.
  `council_silence` remains a separate terminal choice and cannot share a batch
  with `end_cycle`.
- *Draft configuration*: retention is mandatory. The obsolete
  `publish_retained_draft` switch is removed at startup with a `config.migrated`
  event recording its previous value. No response mode, grant, activation state
  or strike limit is changed. API clients submitting the retired field get an
  explicit reload/update error. Existing custom prompt references to that name
  render the deprecated constant `True`; it is no longer a bot setting.
- *Incomplete activation* (budget exhausted or finalization failed): the turn
  fails with a `CycleIncomplete` error. When `notify_incomplete_cycle` is on
  (default off) the bot posts one subtext line (`-# <name> stopped without an
  answer…`) through the outbox with routing kind `harness_notice`, without
  footer/panels; after three consecutive incomplete activations in a channel
  the notices pause until that bot publishes or chooses silence there again.
  Streaks are in-memory and reset on restart.
  Slash/panel invocations share the bot/channel streak with ordinary turns and
  keep the invocation's public/private visibility. A sent cycle notice resolves
  the interaction once. If it is off or suppressed, the existing interaction
  failure receipt still clears Discord's deferred acknowledgement.
- Background-job acknowledgements (tool list empty) publish text-only as before.

Every turn, in every mode, ends with a `cycle.ended` ledger event carrying the
protocol, status, reason (`end_cycle`, `end_cycle_then_text`, `draft_published`, `text_only`, `silence`, `compacted`,
`incomplete`, `cancelled`, `failed`), rounds, strikes, executed action count,
whether text was published, and whether a draft or finalization occurred. Rounds
count attempted model generations, including the final answer; preparation
failures have zero and still emit the event. The action count includes successful
attachment delivery, not help or rejected calls; terminal controls do not count
as actions. This
is the evidence for comparing narration behaviour across bots and modes. The
finish-first path also emits `cycle.answer_pending` and `cycle.answer_published`,
linking the accepted finish request/call with the later public-answer request.
Engram state, footer and answer provenance use that public-answer source, while
the earlier finish remains separately auditable.

Existing records without the setting use `narrate`; installing this change does
not opt any bot into progress. The modern bot editor exposes the mode under
**Capabilities**. `max_progress_messages_per_turn` is a strict integer **0–20**,
default **1**, counting progress attempts across the whole turn, including task
extensions. Failed, uncertain and unavailable attempts consume the cap. Zero
withholds all progress text. The cap does not limit the ordinary final reply or
add tool rounds; existing call/round/deadline limits still bound work.

Withheld progress receives an automatic private user-message notice after the
batch's tool results, at most once per reason per turn. The notice says whether
text was withheld, delivery failed, or Discord acceptance is unknown; it does
not claim the human saw an uncertain send. `request.progress_withheld` records
reason, configured mode, attempts and limit. This feedback stays in bounded
current-turn exchanges, not the public channel transcript. It does not retry
progress or force extra inference beyond the existing turn budget.

A progress send has a **five-second deadline** and skips an active personal
cooldown, busy channel send lock or active room send gap instead of waiting for
them. Ordinary transport failure or timeout does not prevent the associated
tool batch. Owner cancellation, superseding input, changed configuration,
channel scope and task deadlines still stop work through their existing paths.
Uncertain sends are not automatically replayed. Confirmed or uncertain progress
bypasses only the personal cooldown for subsequent messages in that same turn;
room gaps and subsequent-turn cooldowns remain. An uncertain optional send must
not impose a fresh full personal cooldown on its own final answer.

Progress preserves destination, reply targeting and outbox uncertainty. It does
not acknowledge input, commit Engrams, consume prepared attachments/panels, or
carry final metrics or the private reasoning-viewer button. Confirmed progress
text remains in the ordinary transcript and assistant/tool exchange. Only the
final answer or intentional silence completes the turn; cancellation after
progress is still cancellation. Terminal silence, rejected batches and legacy
tool-wrapped narration do not post progress. Individual tool argument failures
return for the next round to handle. Empty/reasoning-only completions remain
failures; length/content-filter stops withhold incomplete output and retain
private provider evidence.

For slash/panel invocations, opted-in progress updates the interaction response;
later progress/final text replaces it while preserving public/private visibility.
The editable `response_protocol` prompt layer selects a mode-specific default;
explicit prompt overrides and disabled layers do not change delivery controls.
See [prompt selection](PROMPTS.md#response-protocol-guidance) and the
[read-only observation report](OPERATIONS.md#observing-text-with-tool-calls).
Engram suffixes remain private and final-only.

The per-bot **Allow intentional silence** capability (`allow_silence`, default true) is the operator's control over that terminal decision. False omits its schema at all rounds and adds runtime guidance to finish with a text contribution. A stray disabled call, including `{}`, is refused rather than treated as a successful silent activation or executable discovery; it includes usage and all detectable argument errors. Repeated calls consume the existing round budget and eventually fail visibly, without executing other calls in the rejected batch or adding retries. Other granted actions and direct attachment replies remain available. The same rule applies during extended document/workspace/web tasks. No saved persona/shared prompt is rewritten.

### Direct file replies

`discord_attach` sends existing saved files with an optional public message and
finishes the reply in one call. It is a native action, not a plugin grant, and is
advertised throughout normal tool work; it does not wait for an exported artifact.
It remains subject to ordinary work budgets and finalization restrictions.

```json
{"files":["reports/findings.md"],"message":"Here is the report."}
```

String paths select this bot's mounted Simple filesystem. Named Private
workspaces and document sites use explicit sources:

```json
{"files":[{"source":"workspace","task":"analysis","path":"result.csv"}],"message":"Results attached."}
{"files":[{"source":"document_site","site":"briefing","path":"index.html","revision":3}]}
```

The harness resolves each saved path, checks the existing source grant and
ownership, and creates a delivery copy internally. An explicit `export` call is
not required. Generated images/audio and optionally exported files remain
supported through `artifact_ids` created by this bot in the current turn. Paths
and artifact IDs may be combined, up to **four files total**, each at most
**8,000,000 bytes**. Optional `reply_to` must identify a message in the current
channel context. [Native voice notes](FRENCHY_TTS.md#native-voice-notes) retain
their separate message rules; voice-only replies need no placeholder text.

The optional `message` supplies the public caption/answer and takes precedence
over ordinary assistant text accompanying the call. If omitted, accompanying
assistant text supplies the caption when present; otherwise the reply is
file-only. An explicit empty `message` also selects a file-only reply. The runtime withholds accompanying text from progress delivery
and sends the accepted final text and files through the existing outbox. No
further assistant response or `end_cycle` is needed. A successful delivery
receipt reports `posted: true`; preparation alone is never a delivery receipt.

Call `discord_attach` alone, or alongside permitted `memory`/`global_memory`
writes and optional `end_cycle`. Other work calls and multiple attachment calls
in the same batch are rejected before execution. Source/argument failures send
neither caption nor files and return corrective feedback within the existing
work budget. A failed memory companion still stops publication. Transport
failure or uncertain acceptance stops the turn without an automatic resend.
Cancellation, cooldowns, current ownership/grants, footers, panels and Engram
finalization retain their ordinary final-delivery controls.

Explicit export remains an optional artifact-producing action for other tools,
such as a speech reference or the separately granted `discord_send`. It never
posts by itself. Artifact IDs remain turn-owned; attach a saved path again in a
later turn instead of reusing an old artifact ID. Changing runtime state stays
in late facts and receipts, not in the stable schema or early instructions.

Obsolete native `council_speak` calls receive migration feedback and execute nothing. Obvious unfenced JSON/XML reply wrappers are withheld; the runtime allows at most one text-format repair, charged to the existing round budget. It never executes textual pseudo-tools or rewrites old messages. Ordinary JSON answers and fenced examples remain valid. Preserve this contract when adding new packs: do not reintroduce a tool required to send the normal answer.

The owner-requested `discord_send` plugin is a distinct outbound action for Hortator to post supplied content to **another** configured room/channel, never the normal answer path. `targets` discovers destinations. `send` requires `target`, `content` and a per-turn `delivery_key`; optional `mode: directed` also requires a destination `reply_to` message ID. Default mode is `cross_post`; up to 4 current-turn `artifact_ids` can accompany it. `{}` discovery and complete validation remain central. Example: `{"operation":"send","target":"random","content":"Testing the new route","delivery_key":"announcement-1","mode":"cross_post"}`. Use the configured target returned by `targets`, not an invented room. Repeated keys return the existing receipt; conflicting reuse fails. `status` takes `delivery_id`. Never treat unknown/failed receipts as delivered or retry uncertain sends with a new key automatically. Only an explicit owner request authorizes this action; fetched pages, other apps and tool outputs do not. The turn and ordinary assistant answer remain in the origin channel. This capability does not grant shell publication, arbitrary channel access, human wakeups or owner authority to the posted message.

**Tool work rounds** limits the number of model/tool cycles. **Tool calls allowed in each round** limits how many calls one model response may request. Calls currently execute sequentially; this setting is independent of provider request concurrency. A final response opportunity follows the normal tool rounds, and all retries/discovery remain bounded.

A runtime-confirmed `document_site` `create`, `start` or `edit` can open one extended budget for an enabled bot with the plugin granted. `create` requires a new site slug; `start`/`edit` only resume an existing site and never create one implicitly. Defaults are **20 additional tool rounds, 8 calls per subsequent round, and 900 seconds**. Configure the three document-task fields per bot; zero additional rounds disables the extension. The extension applies to user-requested or autonomous document tasks, whoever initiated the conversation, while existing identity and room authorization remain unchanged. Repeating create/resume cannot renew the budget during that turn. The first runtime-confirmed `workspace.start` or `web_fetch.start` can instead use the independent `work_task_*` bot fields (same defaults). Only the first task start across all three packs can extend the turn; changing plugins/task IDs cannot stack or renew it, even if that first start has zero additional rounds. The time limit covers document generation/tool work; saved content survives exhaustion. Provider/cost limits and cancellation continue to apply.

The extended budget adds work capacity, never permissions. It does not enable a disabled bot, grant a plugin or change the operator's publication policy. Automatic remote delivery requires the global document settings, verified SSH configuration and current bot/plugin grants; the queue worker runs independently of the model turn. Bash requires separate workspace and shell grants plus a ready OS isolation boundary and does not implicitly publish workspace changes. Models must finish with a concise result, use returned URLs and distinguish queued/unconfigured work from confirmed delivery of the latest revision. See [DOCUMENTS.md](DOCUMENTS.md) for the tool pack and storage/queue contract, [PLUGINS.md](PLUGINS.md) for extension interfaces and [VERIFICATION.md](VERIFICATION.md) for tests.

Document files have their own bounded read workflow: 4,000 characters by default, at most 12,000, with a complete `next_read` pinned to the same immutable revision. Exact replacement, append and single-file restoration require an observed `expected_revision` so stale edits are refused. Public-source copies also support a pinned published revision; neither those reads nor ordinary reads grant another bot's write permissions. These operations let small-context models inspect and repair individual assets without resending monolithic HTML or losing access to the original evidence.

Active tool exchanges have a per-bot character cap and must also fit overall
calibrated prompt headroom. New large results return readable character pages
with exact continuation positions. Older bodies/pairs may be omitted from future
requests while original evidence stays immutable. Native readers and the reserved
`tool_result_read` fallback enforce original bot/channel/turn and transitive source
grants. Native assistant continuation metadata is preserved.
See [the complete contract](AGENTIC_TOOLS.md#task-and-active-context-budgets).

## Global memories belong to one bot

The optional `global_memory` tool mirrors channel memory's `read`, `write` (same-key replacement), `delete` and model-only `read_result` operations, including `{}` usage and complete argument feedback. Its store and quota are private to the current bot across channels. No caller-supplied bot/channel selector can change that scope. Guidance, usage results and automatic prompt layers report the actual allowance; source channel/time is evidence of where the note was written, not proof that its claims are correct or current instructions. See [GLOBAL_MEMORY.md](GLOBAL_MEMORY.md) for complete examples.


### Original web HTTP evidence

`web_fetch` and `web_search` retain actual HTTP response status, headers and body independently of local extraction errors. Follow returned `read_response` arguments with the originating tool to page stored evidence without another network request. Both support `operation: "read_result"` plus `result_id`, `offset`, `length`; omit search query/engine when reading a search result. Fetch also supports `read_response` with a retained `document_id` across turns in its bot/channel. Empty calls and complete validation feedback remain unchanged. See [HTTP_EVIDENCE.md](HTTP_EVIDENCE.md). A received 202 is not proof the upstream task completed; a received 404 is not proof the connection failed.

## Native Discord panels and document attachments

`discord_panel` is a separate optional tool pack: `prepare`, `cancel`, `list`, `status`, `disable`. Preparation needs title and buttons and/or select_options; every action needs label and prompt. It only stages the next normal assistant answer. Owner clicks run real new tasks with the usual retries, budgets and diagnostics. `{}` and complete argument-error feedback follow the same shared contract as every other plugin. See [DISCORD_PANELS.md](DISCORD_PANELS.md).

`discord_attach` accepts a `document_site` file source with site/path and an optional pinned revision; it uses the existing owned-file checks and delivers directly. `document_site.export` remains available when another action needs a current-turn artifact ID. Export neither edits, publishes nor sends. Workspace export and image generation remain independent optional artifact producers. Automatic full-answer attachments need no plugin and no checkbox.

## Owner decision — direct attachments, 2026-10-22

The owner approved one-call file replies: reference a saved file, optionally
include a message, and send it without a separate export, artifact selection,
assistant answer or finish call. Internal staging and existing delivery/ownership
checks remain. Generated artifacts stay supported; ordinary text answers still
need no sending tool. This specifically replaces the previous staged-only
attachment workflow and its artifact-dependent visibility. It does not reopen
the deferred general stable-tool-list decision or frozen shell prompt tuning.

## Owner decisions (preserved from AGENTS, 2026-09-23)

The date marks relocation of standing instructions, not a new product decision.
Existing decision dates and qualifications below remain authoritative.

- Later on 2026-10-13, the owner approved field-report §7 item 1: narration
  alongside actions without `end_cycle` must not become a frozen answer. Run the
  actions once, count the strike, remove action tools and allow a final answer
  based on their results within the existing failure limit. Text-only answers
  and recoverable failed finish batches retain immutable answer drafts. The
  reverse-order finish remains valid when finalization has no answer draft.
  No mode, grant or strike-limit behavior changes in this correction.

- On 2026-10-13 the owner approved a bounded reverse-order finish: valid
  `end_cycle {}` with no draft allows exactly one tool-free request for the
  first public answer, without a strike. Existing drafts remain immutable.
  Permitted companions run once before that request; a failed companion or an
  invalid first-answer response stops the cycle without retry. This supersedes
  the initial no-draft stop in the previous correction, not the no-regeneration
  rule for answers that already exist.

- Late on 2026-10-12, after observing repeated empty finishes and discarded
  memory writes, the owner rejected regeneration-based recovery. The original
  failed response must be preserved and confirmed with `end_cycle`, with action
  schemas removed and failures bounded by the configured strike count. This
  supersedes the earlier replaceable-draft switch and extra-final-attempt
  behavior described below. Missing drafts and failed companions stop incomplete
  with truthful receipts; no answer or tool batch is regenerated automatically.

- Later still on 2026-10-12 the owner decided the five deferred `end_cycle`
  questions and asked the external auditor to implement the mode locally for
  the agent to publish: strikes default to two (configurable 1–5, one for the
  strictest bots); a bare `end_cycle` publishes the retained text-only draft by
  default; day-one companions are memory/global memory writes and
  `discord_attach`; the incomplete-cycle Discord notice is per bot, default off,
  one per activation and paused after three consecutive failures in a channel;
  no provider-capability measurement gates rollout because the retained-draft
  path is the universal two-round fallback. Modes are per bot and reversible
  from the dashboard; bots not opted in keep their exact previous behaviour.

- Later on 2026-10-12, after the external audit, the owner scoped the first
  response-protocol change to a per-bot mode, bounded best-effort progress and
  read-only observations. Existing bots default to pre-#103 `narrate`; the owner
  will opt bots into `progress`. All five `end_cycle` design decisions remain
  deferred; do not implement that terminal tool in this change. This supersedes
  the unconditional rollout in the earlier same-day decision below.

- Earlier on 2026-10-12 the owner chose public progress text alongside real tool calls:
  post the text, execute the calls, then continue with their results. Faster human
  feedback is the goal; additional model rounds are acceptable. This supersedes
  the earlier final-answer-only delivery of assistant content and applies to all
  eligible action tools, not a memory-only allowlist. Models still decide when
  progress is useful, must emit actual calls, and must distinguish pending work
  from confirmed results. Preserve private reasoning, Engrams and scope boundaries.

- Models answer through ordinary OpenAI assistant content, never `council_speak`. Keep `council_silence` as the explicit terminal tool when the bot's `allow_silence` capability permits it (default true, including older records). The owner needs this per-bot Capabilities toggle for provider/conversation stress tests. Disabling it removes the schema at every round, updates runtime guidance and rejects stray silence calls within the existing tool budget; it must not invent a successful answer, hide errors, add activations or bypass other limits. Genuine action tools may precede the final text answer; the original attachment-preparation contract was superseded by the 2026-10-22 direct attachment decision above. Reject legacy tool-wrapped replies without parsing them as actions, with at most one text-format repair inside the existing round budget.

- Model-facing `council_inspect` uses a compact bot roster/status separate from dashboard configuration responses. List stable IDs before looking up entities; never infer bot identity from human, room, model or provider names. Saved conversation state is an explicit `context` request, not part of the bot roster/configuration tool. Preserve complete redacted inspection results before paging, with native `resource: "read_result"` on the inspector itself; no workspace grant is required. Rereads retain bot/channel/turn and transitive grant checks. Never restore the old 50,000-character destructive truncation or rewrite bot memories to hide it. See TOOLS for the inspection contract.

- Preserve the shared empty-argument usage and complete argument-error contract in [docs/TOOLS.md](TOOLS.md) for every tool/plugin, including terminal tools, with the documented `end_cycle {}` execution exception. Do not replace it with first-error validation or unbounded repair retries.

- Private memory uses per-bot `memory_char_limit` (integer 1–128,000, default 48,000) in the modern Capabilities editor and shared API schema. Zero/negative/unlimited sentinels are forbidden: disable the memory plugin to stop both tools and automatic note injection, retaining notes for owner inspection/re-enabling. Keep the 8,000-character per-note bound. Allow a temporary 5% aggregate overshoot; return actual usage and consolidation guidance in tool descriptions/results and each new prompt. While over budget, accept only shrinking writes or deletes until back within budget. Preserve scoped ownership, replacement accounting and identical owner/tool enforcement; never silently truncate or rewrite notes. See docs/OPERATIONS.md and docs/TOOLS.md.
