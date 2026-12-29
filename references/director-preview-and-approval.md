## Gate a sample before a full render

Review the exported sequence, not just individual effects: compare planned and observed section treatments using the [section direction acceptance criteria](section-direction.md#验收看连续段落而不只看漂亮单帧). A sample proves only its own windows; repeat the editorial review across the actual full cut before delivery.

For product introductions and targeted revisions to spatial or physical transitions, also apply [product motion and audio acceptance](product-motion-acceptance.md) to the affected shots. It supplements the active route’s sample and approval gates; it does not change their duration or turn a specific effect into a default.

Create a 60–90 second sample covering the highest-risk selected structures and
representative quiet footage. Do not manufacture four events or structures when
the content does not justify them. With Motion Quality enabled, capture
entrance, midpoint, pre-exit, and post-exit evidence for every compiled render
event; legacy projects retain representative sampling.

Run technical QA and a separate blocking aesthetic review. Tests do not count as
aesthetic approval. Require direct relevance, additional explanatory value,
correct keyword focus, layout variety, speech-synchronous motion, no caption or
platform-UI occlusion, no unjustified face/hand/product occlusion, integrated IP
visuals, fitting SFX, natural energetic cover identity, and no unexplained long
visual stagnation. In an evidence-bound `product_emphasis` window, one face or
hand region may be soft-protected instead of absolutely forbidden, but only
within the configured overlap/time limits, near the hard-protected product,
with a clean exit proven by post-exit geometry. The current semantic brief and
Storyboard must resolve the focus ID and output window; a renderer's own
`approved`, duration, or clean-exit fields are not authority. Count distinct
region IDs, so two hands are never collapsed into one exception. Captions and
the current primary product remain hard
protected; outside that window faces and hands remain hard protected.

Snapshot, connector, and generated-human anatomy evidence must be a real,
decodable image at reviewable resolution. File existence or placeholder bytes
never constitute visual evidence; hash-bound evidence records are preferred.
General review frames must be at least 320x180 (in either orientation). Anatomy
review requires three unique images for `full_frame`, `left_hand`, and
`right_hand`; structured records must declare the role and hash.

Motion Quality sample approval additionally requires
`sample-qa/creative-review.json` and `review/creative-review.html`. The review
binds distinct aligned 60–90 second baseline/candidate media, the exact compiler
contract and Storyboard, every event's four-phase receipts, passing automated
gates, SFX-off/on and optional BGM-off/on auditions. It starts pending. Hash
drift marks it stale and clears any prior decision. The page can submit only
pending correction proposals; it cannot approve the sample or mutate artifacts.

When the sample audio plan contains `cue` decisions, the Director must first
mix every current, hash-bound SFX asset into the complete HyperFrames candidate
under `work/director/review-media` and write
`work/director/sample-qa/sample-review-mix.json`. The receipt
binds the raw render, audio plan, ordered event/asset inventory, FFmpeg command,
mixed output, and full decode. Missing, reordered, replaced, or stale cue bytes
invalidate the review candidate. An `intentionally_silent`-only plan keeps the
raw HyperFrames candidate and does not create a fictional mix.

When captions are required and no existing burned-in layer is independently
verified, do not review the raw HyperFrames `sample-preview.mp4`. Apply the same
hash-bound caption asset to both baseline and candidate, write the two
captioned review files under `work/director/review-media`, fully decode them,
and bind the exact FFmpeg subtitle filters in
`sample-qa/sample-caption-delivery.json`. Never write derived review media into
the HyperFrames project because it would invalidate renderer-source receipts.
Changing the caption track or either review file invalidates paired approval.
The candidate input to this caption-last step is the verified full-sample SFX
mix when cue decisions exist; captions must never be burned before that mix.
The default caption asset remains video-use `master.srt`. An explicitly enabled
`editing.caption_treatment.mode=semantic_emphasis` compiles current captions and
the current semantic brief into a deterministic `master.ass` plus
`caption-emphasis-plan.json`. It may emphasize at most two source-matching
semantic anchors per phrase with bounded brand colors, weight, and 105–120%
scale. For narrow portrait canvases it may add deterministic display-only ASS
line breaks for long phrases; the authoritative text and timing do not change.
For any bounded sample, plain and styled alike, the Director first derives a
hash-bound, source-faithful rebased `captions.sample.json` and `master.sample.srt`;
it must never burn the full-source SRT directly onto the shorter review media.
This applies even with Motion Quality off. The Storyboard's numeric
`composition.source_start` and `source_end` are seconds on the **edited output**,
not source timecodes. Bind the current EDL and Storyboard. Seek only the full
`base-preview.mp4`; the candidate is already local to the window. Even with
captions off, compare the same interval. Do not seek both sides or replace
the full baseline. A same-length file is not proof: check the first and last
action and the first complete spoken phrase on both sides.

When sample QA requests a pair and both local inputs have been checked, use
`python -B scripts/director.py prepare-sample-review --project PROJECT` with
permission for local preview work. It prepares only the paired files, not a
full render or approval. Resume through `sample_qa` and review those files.
The gate binds the actual media, caption artifacts and receipt. Do not
reuse an old approval after a changed sample or caption decision.

For semantic emphasis:
Each anchor must be an exact `approved_visible_copy`. Before rendering,
`captions.json` must match `master.srt` text, segmentation, and millisecond
timing; completion rebuilds the canonical ASS and plan byte-for-byte from
current project inputs, measured canvas, and config. Enabled styling cannot
silently fall back to plain SRT, and default-off projects cannot self-enable it.
It may not paraphrase, add a claim, highlight a non-matching word, animate
character-by-character, or change timing/segmentation. `master.srt` remains the
hash-bound text authority and legacy projects remain `plain`.

Only after the sample passes and the user approves may the director render the
full HyperFrames motion and final universal media.

The full chain after approval is `full_hyperframes_storyboard` →
`full_hyperframes_qa` → `final_render` → `final_compose` →
`derived_content` → `manual_finish_handoff` → `delivery_qa`. The derived-content
stage is a no-op unless an evidence-bound clip, podcast, or localization module
is enabled. The manual stage is a no-op unless
`delivery.manual_finish.enabled=true` with backend `opencut` or `other_nle`, so
the default one-shot workflow is unchanged. `full_hyperframes_qa` requires
strict HyperFrames checks, reviewed snapshots, and Studio/render parity at
matching times. Motion Quality projects require all compiled events and all four
phases; legacy projects retain representative parity. The report compares
geometry, visibility, animation phase, connectors, clipping/cropping, caption
occlusion, and the exact receipt-bound image hashes within the project's
configured tolerances. Failure blocks render authorization and final delivery.
Authorize rendering only through `authorize-final-render`; the authorization is
bound to the exact full Storyboard, vocabulary audit, commands, and QA evidence,
and expires when any of them changes. The final stage requires the actual cover and
identity review, final audio plan and provenance, final aesthetic snapshots, a
full decode report, and two platform reports that validate the same universal
file hash.

Schema v11 migrates v1–v10 projects in memory without rewriting user YAML. It
requires explicit `identity.mode`, keeps `motion_quality` and advanced runtimes
off for migrated projects, and records `delivery.required_assets`. Before
`delivery_qa`, reject any required stage that is only `contract_ready`.
`third_party` identity forbids HongRun face/IP assets, personal intro/outro, and
first-person brand expression. `caption_delivery: none` is the only caption
asset opt-out and must remain an explicit evidenced `not_applicable` decision.
`polish_existing` is not proof of visible captions. A selectable track is
not mapped by the video/audio export. Check language, text and timing
against the retained speech before applying the output-timeline captions
last. If switchable subtitles are a requirement, stop: this path burns
captions and must not claim to export a selectable track.

Check suspected baked-in text on actual frames with player captions off.
Never treat interface labels, an auto-detection or a soft track as proof.
Record a verified visual decision separately in
`work/director/burned-caption-review.json`: current original `source_sha256`,
`verification_status` = `verified`, boolean `detected`, actual `reviewer` and
nonempty `evidence` describing checked frames and coverage. Keep it separate
from regenerated input analysis. Only a verified visible layer waives
burn-in; confirm it survives cropping and overlays in the export. For
partial coverage or unclear results, resolve before proceeding.

An audio plan is `asset_ready`
only after it validates against the Storyboard and its materialized cue/BGM
files are hash-bound. Record unavailable optional BGM separately from an
explicit disabled choice. A cover is blocking only when configured/produced or
required by an enabled publish package; otherwise its absence remains truthful
and does not create a second video deliverable.

Schema v11 adds `motion_quality.portrait_brand` as an explicit, default-off
HongRun/self talking-head capability. It requires grammar version 2, one frozen
Style Reel direction, a configured profile path, and the named-user brand gate.
It rejects third-party/generic/screen-tutorial enablement, fixed-cadence fields,
unknown portrait options, altered A/B/C direction sets, and attempts to disable
user approval. Its six additive portrait schemas and cross-contract rules are
validated by contract fixtures with absolute current file/hash references,
exact semantic/render event inheritance, deterministic non-card fallbacks,
sonic decision coverage, aligned Style Reel inputs, and HongRun-only approval.
Style Reel audition evidence is event-specific: bind the current audio/sonic
plans and authorized cue, decode PCM, prove the off track is the exact voice
window, prove the on track retains it plus an audible matching cue, reject any
unplanned residual energy outside that cue window, and display only those
receipt-bound tracks. The lexical project `assets/sfx` root and every child must
remain inside the project and may not be replaced by a Junction or symlink.
Synthetic phase-image comparison must match the frozen deterministic geometry
for its named direction and reject direction-set rotation, palette-only,
tiny-marker-only, static-phase, or non-clean-exit evidence;
it remains technical fixture evidence, never brand-aesthetic approval.
WP0 is therefore a default-off contract/migration foundation, not evidence that
all six contracts are already consumed by the Director. WP1/WP2 consume the
profile, energy map, and motion contracts. WP3 additionally compiles the exact
PBM-S01 through PBM-S05 sonic decisions into the existing audio plan, copies
only current rights-bound local motif assets, binds every decision back through
the current sonic-library manifest and frozen registry, and leaves FFmpeg/audio
QA as the sole mix owner. Audibility may attenuate the compiled starting gain,
but only a freshly decoded and remeasured off/on audition may authorize that
change. Cue-bearing portrait samples always require the current full-sample mix
and receipt, including on resume; all nested library, rights, audition, and mix
bytes are stage inputs. Its short-media evidence proves technical identity,
timing, audibility, and receipt validation only. WP4 adds a deterministic Style
Reel planner and a separate `portrait-style-review.html`: one current authority
manifest transitively binds source, validation EDL, source/output word
transcripts, semantic brief, captions, voice stem, audio policy, subject
evidence, profile, and ordered event set. The exact 30–45 second window must be
covered by the current video-use EDL; PBM-07 requires a typed independent
in-window chapter boundary. Three isolated HyperFrames-owned render requests
remain blocked until a current explicit HongRun window-confirmation receipt,
bound by SHA-256 to the reviewed files, exists. Completed fixture reels must have the same duration, exactly
one video and one audio stream with matching geometry, distinct current bytes,
exact direction contracts, and four decodable event-phase images per event.
Every event exposes current voice/SFX-off and SFX-on auditions. The review page
synchronizes baseline plus A/B/C, exposes semantic rationale and audio
auditions, and can submit only pending correction proposals protected by
Director-generated short-lived local session nonces. Synthetic fixtures remain
`pending` and cannot record brand approval
or authorize renders. A real-project `awaiting_user` review additionally needs
the later WP6 HyperFrames runtime, caption-last, voice/mix, and parity evidence
gate. The first named-user taste approval, second-topic repeat-use answer, and
explicit second-topic face/hand/product/caption review are retained. The exact
opt-in route is therefore `real_project_validated`. Production-default maturity remains a separate explicit
promotion that is not implemented in this release. Repeat-use willingness is
not sufficient, and a future promotion must first define a separately trusted,
current-evidence-bound HongRun approval authority.

For the first real portrait Style Reel, keep the reviewed `pending` JSON
immutable and let `wp6-review-package.json` carry the `awaiting_user` state.
`record_style_reel_user_decision` may accept that pair only after it freshly
revalidates the entire WP6 package and writes a separate explicit-decision
receipt whose SHA-256 detects later file drift. This is an integrity record, not
encryption or identity authentication. A selected direction creates a project-local provisional
portrait Golden plus a pending preference candidate. The Golden binds the
exact profile snapshot, selected contract/media/phases, HyperFrames technical
evidence, audio identity, project configuration, decision receipt, current Git
base, and scripts/tests source-tree hash. It records one of two required real
validations, keeps `production_default=false`, and never treats the user's
general approval reason as permission to infer additional taste preferences.
Any source-tree or bound-artifact drift invalidates it. A second materially
different HongRun portrait topic and another named-user repeat-use approval are
required for `real_project_validated`; promotion from that state to
`production_default` is deliberately unavailable in this release. It requires
a separately designed trusted approval authority, current implementation and
real-project evidence bindings, and a new explicit HongRun decision.

Before creative planning, require the schema-v8 governance chain:
`provider_governance` chooses only configured providers and writes a scored
decision plus a hash-bound cost ledger; reserve only immediately before an
actual adapter call, reconcile success and failure from configured actual-cost
evidence, reject calls without a currently selected task provider, preserve the
ledger across resume as a controlled mutable artifact whose stage receipt is
atomically refreshed after every legal transition, and block delivery while any
reservation remains unresolved. Treat any positive incremental monetary cost as
paid and require current user-plan evidence. Every successful call must produce a
hash-bound result receipt with a recomputed output-file inventory; an in-flight
reservation requires explicit reconciliation and must never be called again on resume.
`production_contract`
binds the approved preservation, visual-density, audio, cover, provider, and
derived-output promises; and `brand_motion_playbook` compiles profile and design
tokens into deterministic JSON, CSS, and `DESIGN.md`. Missing paid authorization,
quota, rights, or a real provider must become `unavailable` or
`action_required`, never synthetic success.

Run `visual-dynamics-qa.json` at sample and full-project gates. For legacy briefs
it retains the existing cadence and family checks. For decision-complete briefs
it reports event/family counts only as context and gates semantic decision
coverage and exact render-subset binding instead of numerical density. It also measures
evidence-backed quiet intervals,
IP integration, connectors, audio decisions, caption/face/UI protection, and
canvas bounds without rewarding random density. When Golden Editorial Regression
is enabled, sample approval creates the baseline and full QA blocks structural
drift unless an approved correction-ledger entry explains it.

Treat `quiet_source` as an editorial decision, not as a rendered motion beat.
Keep it in semantic evidence, but exclude it from HyperFrames motion
selectors, motion-sidecar assertions, SFX requirements, and four-phase motion
snapshot plans.

The approved Golden baseline is part of `preview-approval.json` by absolute path
and SHA-256 and is itself a hashed preview-approval stage artifact. Validate its
source inputs and integrity before comparing anchors. Snapshot mutable approved
cover evidence before baseline creation, and route corrections to the artifact
that actually owns each decision (Storyboard, semantic brief, audio, or cover).
Compare anchors, families, removed events, quiet/IP decisions, connectors, SFX,
BGM, cover route, and rejected-event structure. Apply an exception only when the correction ledger
still passes its target, before-value, approver, and related-file hash guards.
