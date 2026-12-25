## Audio, cover, and delivery

Before adding music, ambience or effects, use the [GPT Sound workflow](bgm-provider-cascade.md)
to distinguish existing audio from new layers. Follow the [audio gates](quality-gates.md#audio)
on the actual mix. Generating a clip does not authorize its use, satisfy a
required cue, or replace any project-specific sound registry.

Keep speech dominant. Make BGM optional and enabled by default only when an
authorized asset exists; duck it under narration and provide an off switch.
Control how many motion events exist through semantic and pacing gates, then
give every selected non-quiet event one treatment-specific SFX motif unless a
per-event review records why silence is safer. For multi-phase motion
under continuous narration, prefer a restrained 0.6–2.2 second layered or
multi-note motif whose attack, internal notes, and tail follow reveal, relation,
and settle phases; do not rely only on sub-250 ms ticks that can disappear under
speech. Use one primary motif per visual beat and confirm the actual mixed
preview remains clear rather than increasing loudness blindly.

Require an explicit audio decision for every non-quiet visual event: `cue` or
`intentionally_silent` with an event-specific reason. Let the project choose an
adaptive coverage target; a richer personal profile may request 100% coverage
without making that the global default. For every cue record the event id,
asset, family, landing time, duration, volume, and measured post-gain level.
Apply a same-file cooldown and a minimum unique-asset ratio, then verify a real
mixed preview. When at least two cues are selected, cap one SFX family's share
(default 0.5) so transposed copies of the same motif cannot masquerade as
variety. Do not accept a nominal volume value as proof that a cue survives
continuous speech.

For an explicitly enabled HongRun portrait-brand v2 project, compile only the
versioned PBM-S01 crystal pulse, PBM-S02 orbit sweep, PBM-S03 contrast dyad,
PBM-S04 chapter lift, and PBM-S05 warm resolve families. Each technically ready
family needs at least two current, rights-bound, perceptually distinct variants;
pitch-only copies do not count. Map word landings within 80 ms, gesture peaks
within 120 ms after source-to-output EDL mapping, and chapter leads within
180 ms. A missing or stale authorized variant becomes event-specific
`intentionally_silent`; it must not select a different visual recipe. Explicit
SFX disablement also produces complete silent decisions. Do not call these
motifs brand-approved or production-ready until the real Style Reel and named
user gates pass.

Do not treat `has_existing_bgm: true` or an audio stream as proof of audible
background music. Require measured source-presence evidence; long near-silent
gaps make the declaration unverified. When source music is not measurably
present and an authorized project asset exists, use that asset at the configured
preview level and let FFmpeg apply speech-driven sidechain ducking in final
composition. Record both BGM-on and BGM-off review evidence even when only the
default-on universal file is delivered.

Measure loudness and true peak from the exact post-AAC delivery bytes, not from
the pre-encode mix. Treat unsafe true peak as blocking. Leave encoding headroom
(the reference final-compose target is -1.5 dBTP) and require the delivered file
to remeasure at or below -1 dBTP before platform approval.

When `audio.normalization.enabled=true`, compose to a private intermediate,
perform two-pass EBU R128 normalization, copy the video stream into the final
universal MP4, and bind pre/post measurements plus source/output hashes in
`audio-normalization-report.json`. A successful BGM provider result in the full
`audio-plan.json` must flow automatically into final composition; do not require
the user to copy its path back into `project.yaml`.
Bind the pre-normalized composition to the current motion render, selected BGM,
full audio plan, exact FFmpeg arguments, schema, and Director version. Reuse it
only when both that signature and its output hash match. Validate first-pass and
post-normalization measurements plus target tolerances; a nominal `pass` field
alone is insufficient.

For a real-person cinematic cover, use multiple authorized photos as identity
references to regenerate a topic-specific scene, pose, wardrobe, expression,
lighting, and depth. Do not paste a cutout onto a generic gradient. Prefer
natural eye contact, a credible slight smile, open posture, and visible energy.
Choose cover exports by [publishing slot](adaptive-aspect-layout.md#platform-covers), independently of the video canvas. For the usual WeChat Channels + Douyin episode handoff, use the shared portrait and Douyin landscape pair described there.

Let the enhanced cover planner choose among `reference_regenerated`,
`authentic_frame_editorial`, and `real_person_ip_hybrid` from explicit semantic
direction and available authorized assets. Keep regeneration as the normal
personal-cinematic route; use an authentic frame only when it is deliberately
selected, and use personal IP only when it adds topic meaning. Generate
`cover-editorial-plan.json`, two structurally different template candidates,
local exact typography, thumbnail previews, and per-candidate `cover-*-qa.json`.
Block promotion on missing evidence, unsafe boxes, subject/title collision,
unreadable thumbnail type, or missing supporting-asset provenance.

Agent review may pass topic relevance, composition, expression, energy, and
multi-photo reference provenance, but it must not approve personal likeness on
the user's behalf. Record an unconfirmed likeness as a resumable
`action_required` delivery state, not a workflow failure. Complete cover QA only
after the user explicitly approves the regenerated identity.
For an authorized generic/editorial cover with no depicted identity, record
`identity_applicable: false`; topic relevance and visual energy remain blocking,
but do not invent identity references or request a meaningless likeness approval.

Produce one universal MP4 by default and validate that same file for Douyin and
WeChat Channels. Create multiple MP4s only when a real transform, codec, aspect,
or layout difference is necessary; never duplicate byte-identical videos under
platform names.

Deliver the universal video, cover, editable HyperFrames project, director state,
EDL/transcript/caption artifacts, semantic brief, storyboard, audio plan,
provenance, video-use final edit-correctness evidence, technical QA, aesthetic
QA, and honest remaining limitations.

Every completed normal full render must also create
`work/director/editable-delivery/editable-delivery-manifest.json`. This standard
repair kit is not the optional layered NLE package. It must bind the immutable
automatic master, the actual full HyperFrames render before Director applies its
new caption layer, a copied UTF-8 `master.srt`, a deterministic styled
`master.ass`, the caption style plan, a current HyperFrames project inventory,
and a Chinese usage guide. If semantic caption treatment is disabled, derive the
ASS from the current SRT with the configured base typography and no invented
highlight. Track every nested file and authority hash so drift reopens
`final_compose`; do not perform a second video render merely to build the kit.
“Caption-free” means free of the new Director caption layer—it cannot remove
captions already burned into the source.

Treat SRT as editable text/timing authority and ASS as a style-preserving
reference. Do not claim that Jianying, ChatCut, or another editor supports ASS,
can import the retained HyperFrames project, or has received a native draft
unless that exact capability has separate current evidence. The burned automatic
master remains a reference; its pixels are not editable text.

When optional manual finishing is enabled, create `handoff-manifest.json` from
files that actually exist: immutable source, automatic master, optional clean
A-roll, output-timeline captions, optional transparent motion layer, BGM/SFX
stems, cover, and the requested modification list. Every available file must use
an absolute path and current SHA-256 plus type, purpose, and provenance. Mark a
missing optional asset `unavailable`; never invent a file or hash. Continue to
deliver only one universal MP4.

When schema-v13 `delivery.manual_finish.nle_package.enabled` is explicitly true,
also build the editor-neutral `nle-package-v2` from current, hash-bound assets.
At minimum `balanced` contains the immutable automatic reference, clean A-roll,
UTF-8 SRT, available semantic-caption references, layer timeline/OTIO, rights and
compatibility receipts, and a deterministic Chinese Jianying Desktop import
guide with current blank-project screenshots. The guide must include exact
project canvas/frame-rate values, folder-by-folder import order, event-local SFX
placement, SRT-versus-ASS styling limits, the HyperFrames deep-edit boundary,
and the five-task human canary.
Package motion, personal-IP, audio, cover, and modular text-free outro layers
only when their real current artifacts and rights evidence exist; otherwise mark
them unavailable. Never generate or claim a Jianying native draft, API, CLI,
MCP, or headless renderer. Technical package validation remains separate from
the five-task HongRun import/editability canary, and no long-video render is
required to build or validate this handoff.
For a HongRun `luminous_intelligence` modular outro, first compile a 3–6 second
preview-only HyperFrames source project. Package its rights-bound copy/timing
JSON, independent SVG action icons, and deterministic source-project ZIP while
keeping the text-free overlay and reference composite unavailable. HyperFrames
strict check and snapshots do not authorize rendering: set
`render_authorized=false` until HongRun approves the preview.
After explicit approval, record a drift-only approval receipt, render the exact
3–6 second source as (a) a text-free ProRes 4444 alpha layer and (b) a reference
composite, full-decode both, verify midpoint transparency and clean post-exit,
and require the reference bytes to match the approved appearance. Package the
alpha layer, native-copy instructions/icons, reference composite, and current
source archive separately; approval never implies Jianying compatibility.
When `motion_layers` is enabled, a current renderer payload exists, and external
execution is authorized, derive one zero-based transparent HyperFrames project
per approved event without mutating the retained source project. Render only
those event windows, require decoded alpha plus non-empty/non-opaque coverage,
clean exit, exact canvas/rate/duration, and black/white/busy-background proofs,
then package the ProRes 4444 candidates with exact timeline offsets and a
deterministic HyperFrames source-project ZIP. Keep Jianying alpha compatibility
pending until the named human canary; a verified codec is not an import claim.

When schema-v13 `delivery.manual_finish.jianying_native_draft.enabled` is also
explicitly true, require backend `other_nle` and the current layered NLE package.
Compile its EDL, SRT, layer timeline and available asset hashes into one
frame-exact `jianying-draft-plan.json`; emit `draft-status.json` and a Chinese
guide. This Director route must remain default-off, must not launch Jianying,
inspect or write its draft store, install dependencies, or claim a real native
project. Isolated synthetic fixtures are test evidence only. The separately
approved WP4 boundary may install exactly one fixed target only inside a
marker-bound project-local synthetic test store, without enumerating siblings,
and may roll it back only while its complete receipt inventory is unchanged. It
cannot address the real Jianying store. The approved WP5 generation route may
execute the exact pinned adapter only to create a new candidate below the video
project's own output root. Its unpublished tree is a hidden sibling of the
final build under `published/`, protected by output/tree handles and promoted
by the already-open tree handle. Its API must not accept or discover a
Jianying APP draft location; it emits a Chinese whole-folder manual-copy guide.
Preserve the automatic master and editor-neutral package on any native-adapter
failure. Run the project-local entry point in
`scripts/jianying_native_real.py` only with the canonical plan, project-local
virtual-environment Python, exact approved interpreter/`pyvenv.cfg` hashes,
pinned wheel set and editable-delivery manifest;
optionally pass the matching Director status and handoff together so successful
validation refreshes `native_package_generated` and `candidate_root`. No CLI
argument may represent the Jianying APP draft location. Use Python `-I -S`, the
exact offline adapter/dependency wheel hash lock, a controlled project-local cwd
and a reduced environment. Bind the request bytes, authorized root and every
media source path/hash before loading the adapter. Pin the complete authorized
directory chain and file handle for every child-process input, including the
runner/lock/locked-I/O source chain, until the child exits. Because this Windows
route does not enforce or audit network blocking, record network evidence as
`unknown`, never as a proven `false`. The orchestrator passes no APP draft-store
path, but third-party file access is not OS-audited and must also remain
`unknown`. Real Jianying open/edit/export remains a
separate human gate.
In `layered_reconstruction`, project one base clip per EDL output range and
preserve gaps as empty timeline time. `clean_a_roll` is a conformed output-time
asset, so the canonical plan records each base `source_start_frame` from its
output start; the real adapter must consume that explicit field and must not
substitute the raw EDL source in-point. Event-local media uses source frame zero. Bind event SFX to probed
48 kHz stream metadata and the current audio-plan gain. Re-parse the source
plan, all package JSON, fallbacks, inventories and size limit independently;
unknown programming errors must surface, while expected optional-adapter
failures write a tracked `unavailable` status without invalidating fallbacks.

Record every approved adjustment in `correction-ledger.json` with event ID,
file/selector target, property, before/after values, reason, approver, approval
time, and related file hashes. The ledger tooling must validate its before-value
guard and its regression suite must replay at least one representative structured
correction. Do not mutate an output silently outside the ledger.

If a human-finished file is absent, set `manual_finish_handoff` to
`action_required`; never mark it complete on the user's behalf. When it is
returned, bind the receipt to its exact hash, invalidate any prior delivery QA,
perform a full decode, and require fresh caption, audio, representative visual,
video-use final-edit-correctness, aesthetic, and platform checks against those
exact bytes. A missing, changed, or stale return reopens the manual stage and
`delivery_qa`.

Before declaring this Skill implementation complete, run the six-type fixture
suite in `tests/fixtures/acceptance-scenarios.json`. It covers landscape screen
tutorial, portrait talking head, published-edit polish, two-person interview,
noisy/hotword audio, and screen-plus-camera mixed footage. The suite checks
captions, preservation, semantics, repetition, geometry, SFX/BGM, parity, and
small-correction cost. It is an automated contract fixture, not evidence of
human aesthetic quality, personal likeness, or live platform performance.
The retained report must match the current fixture-source and evaluator hashes,
all evaluator dependency hashes, and the freshly recomputed complete eleven-check
contract. It must contain six unique fixture types and IDs and scenario evidence
hashes. A copied, truncated, or manually edited `status: pass` report is not
completion evidence. In addition, generate a real short MP4 for every required
type and run decode, probe, audio, and representative-frame technical QA.
Retain the six-media manifest with current media, report, sampled-frame, and
implementation hashes. Retain a zero-skip full-test receipt bound to the current
scripts/tests tree and required regressions. Completion audit must freshly
rebuild capability/toolchain discovery, verify all five HyperFrames Skill file
hashes, and validate Director-generated strict-check/render receipts; a copied
render or a standalone `pass` field is not execution evidence.

## Schema-v9 optional execution capabilities

Event-level rendering is default-off. When enabled, accept only explicit
HyperFrames event-window and assembly commands with frame, audio-sample,
visual-equivalence, and ordered-segment-hash evidence. If equivalence cannot be
proved, fall back to the complete HyperFrames render when configured; never
substitute PIL cards or FFmpeg motion.

Cover reference packs remain private local production artifacts. Require
authorization, role coverage, distinct content hashes, at least two identity
references, matching expression, deterministic selection, and two structurally
different candidates. User likeness approval remains a separate gate.

Preference learning writes pending candidates only from explicitly approved,
hash-current corrections; it never auto-applies them. Feedback accepts only
user-exported release-bound snapshots and never treats repeated observations of
one publication as independent videos. Portable audit and release packs are
default-off, sanitize/exclude sensitive material, require privacy/rights and
publication evidence, remain local, and never upload.
Their output directories must be project descendants. Audit replacement first
verifies the old bundle and builds/verifies the new bundle off-path; release
packing requires exact publication-scope rights coverage for the video, cover,
and publishing copy and revalidates every copied or reused byte.

## Legacy compatibility

Keep legacy scripts for old-project reproducibility, but do not call
`attention_planner.py`, `materialize_dynamic_artifacts.py`, or
`build_dynamic_hyperframes.py` from the director path. Migrate a legacy project
by creating professional owner artifacts and resuming `director.py`; do not copy
its old hardcoded captions or card list into the new chain.
