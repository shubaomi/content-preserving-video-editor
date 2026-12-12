## Author meaning before motion

Before semantic planning, run `evidence_acquisition`. Bind its bundle to the
exact source and word-transcript hashes. Record display rotation/aspect,
representative frames, scenes, subject/face/UI/caption regions, OCR when
enabled, design tokens, and existing edit/audio/caption/cover evidence.
Default frame evidence must use bounded full-duration coverage rather than five
fixed percentage samples. Record every frame's timestamp, owned coverage window,
hash, and sampling policy so an event cannot cite an unrelated part of a long
video. Fail closed if a managed extraction returns fewer frames or different
timestamps than requested, and require every timestamped target frame cited by
an event to have overlapping ownership coverage and an actual capture timestamp
no more than 15 seconds from that event. A capped long-video sample that cannot
meet that distance is blocked until an event-specific supplemental frame is
supplied; the built-in sampler does not yet capture that frame automatically and
must never widen fictional ownership. Keep expensive scene, tracking, and OCR
adapters optional.
An explicitly enabled protected-region review may use schema2 time-bounded
present/absent/unknown/lost observations with truthful manual or detector
provenance. Validate every retained EDL window; missing or lost coverage remains
action-required even when optional motion-quality mode is disabled. Never
reinterpret manual geometry as detector output. The Director may reuse source
frames only after checking the exact source, sampling policy and all frame hashes.
PySceneDetect, MediaPipe, and PaddleOCR are optional command adapters and remain
disabled for legacy projects unless explicitly enabled.

Have the LLM read the raw word transcript and necessary evidence frames. First
identify chapters, claims, causal links, contrasts, steps, numbers/results,
demonstration actions, and emotion. Then write `semantic-brief.json` with direct
transcript word IDs, quoted evidence, source times, frame evidence, a relevance
rationale, and the intended viewer takeaway. When `motion_quality.enabled=true`,
use semantic schema v3 and `opportunity_model=decision_complete_v1`. Record every
meaningful opportunity in source/output order with exactly one of `render`,
`annotation`, `caption_only`, `reuse_source`, `quiet_source`, or
`action_required`, plus a non-empty decision rationale. `action_required` must
pause the stage; it is not a synthetic decision.

When `cover.editorial.enabled=true`, also write an evidence-backed
`cover_direction` with a short headline, one to three highlight terms, eyebrow,
optional subtitle, tone, visual concept, subject side, visual route, and existing
semantic event IDs. Do not invent a cover claim from generic keywords. Read
[generative-cover-workflow.md](generative-cover-workflow.md) before
producing an enhanced cover.

After a semantic brief is approved, treat it as an immutable meaning contract.
With the decision-complete model, the Storyboard contains exactly the ordered
subset whose decision is `render`; non-render opportunities stay in the brief
and must not be serialized as motion. Each rendered event inherits its semantic
ID, anchor, transcript word IDs, source/output window, frame evidence, rationale,
viewer takeaway, and approved visible-copy list. Legacy schema-v1/v2 briefs keep
their existing one-to-one compatibility behavior. A renderer may change layout and animation;
it must derive an explicit `visible_copy_manifest` exactly from that approved
copy. All other strings must be approved copy or an explicitly allowed metadata
path; nested authority fields and arbitrary render props are rejected. Missing,
reordered, unrelated, or extra-copy mappings block HyperFrames QA. Final
rendered DOM/OCR comparison remains a separate HyperFrames visual-review gate;
the JSON contract does not claim to inspect pixels by itself.

With Motion Quality enabled, evidence acquisition also writes
`adaptive-layout-constraints.json`. Portrait talking-head footage protects
verified face, hand, and caption regions; landscape screen footage protects
verified critical UI and captions. Missing required region evidence produces a
`caption_only`/`action_required` fallback and never an invented safe zone.
Each Storyboard render event must explicitly set `target_binding_required` and
`target_binding_ids`. Targetless recipes use `false` plus an empty list;
source-bound focus/highlight/callout/connector recipes require resolved,
schema-valid binding files in the sample or full target-binding directory.
Bindings are checked against the semantic event, source/output windows,
visible/lost observations, state signatures, evidence hashes, and active
windows. Scene, route, modal, scroll, zoom, layout, visibility, and rotation
changes invalidate static geometry. A lost target exits, uses an explicitly
declared fallback, or pauses for action; it never holds a stale box.

The Director-owned Motion Quality Engine compiles the complete decision set to
`motion-design-contract.json` before HyperFrames authoring. It validates the
seven frozen contract schemas and selects only from the versioned
`references/motion-recipes-v1.json` registry. Selection uses the approved
semantic role and structured form, never transcript keywords, a time cadence,
an event/family quota, random template rotation, or SFX availability. Every
recipe declares entrance/explain/hold/exit poses, runtime, orientation layout,
proof requirements, cost, and a deterministic fallback. Unmet target, identity,
layout, state, evidence, or advanced-runtime preconditions follow that fallback
chain or become `action_required`; they never create guessed geometry.
HyperFrames receives `hyperframes-choreography.json` and may implement only the
compiled recipe/copy/windows/bindings. A Storyboard that changes the recipe,
choreography fingerprint, semantic parent, or target bindings fails before QA.
Sample and full scopes keep separate motion contracts and choreography files.

Content format is a first-class motion input. Screen/product footage may use
target-relative focus boxes, connectors, comparison panels, and process rails.
Portrait talking-head footage uses a separate expressive grammar built from
face-safe kinetic typography, rhythmic word emphasis, side rails, depth/light
accents, semantic cutaways, and chapter energy changes; it must not fall back to
floating dashboard cards merely because those templates exist. The generic
content-format grammar remains `fixture_validated`. The exact opt-in HongRun v2
`luminous_intelligence` route is `real_project_validated` for two materially
different, explicitly reviewed portrait topics. The second review permits one
bounded face-or-hand soft overlap only during an independently approved
product-first explanation window; product, captions, platform UI, and every
other event remain hard protected. This is not a promise of
CapCut/Jianying-equivalent taste and does not make the route a production
default. A technically publishable sample may still fail the user's brand-taste
gate; record that reservation and do not promote it away.

Record a separate opening-hook decision for every video. Select a duplicated
2–6 second cold open only when a transcript- and frame-backed excerpt is
self-contained, immediately specific, and has clean word/visual boundaries.
Otherwise record `not_selected` with evidence. In `preserve` or
`polish_existing`, a hook proposal stays separate from the approved EDL until
its duplication/reorder is explicitly approved; never treat retention scoring
as permission to alter chronology.

Use deterministic rules only to reject:

- low-information anchors such as `打开`, `点击`, `添加`, or `然后` alone;
- repeated anchors inside cooldown;
- subtitle repetition, overlap, overflow, collision, or filler;
- unsupported long quiet gaps without stored source-activity frames.

Do not use keyword scoring, fixed cadence, minimum event counts, or family
quotas as semantic authors. Density follows the recorded opportunity decisions;
an evidenced quiet/source/caption decision is complete coverage, not a missing
effect.

## Require real HyperFrames variety

Route the task through `talking-head-recut`, `embedded-captions`,
`general-video`, or `motion-graphics` from content evidence. HyperFrames remains
the composition owner. An explicitly configured media-use/Registry/Catalog
adapter may resolve evidence-backed `asset_request` entries; missing commands
must be reported as unavailable, never represented as downloaded assets.
Pass requests through the generated, hash-bound
`work/director/media-catalog-requests/<request-set-sha256>.json`; each request
set has an immutable manifest so concurrent jobs cannot overwrite one another.
Require the adapter command to accept its
`{request_manifest}` placeholder and require every decision to echo the request
hash, query, purpose, asset hash, provenance, and rights basis. Never allow an
asset request to override its canonical semantic event ID.
Remotion may render only named events backed by existing, absolute, hash-bound
React component files plus current hash-bound parity and license records. The
Director recomputes decodable reference/render image differences and requires
the component manifest to bind `visual_only` plus `audio_policy: forbidden`, or
matching bound audio bytes. Legacy path
strings, arbitrary attachment bytes, self-declared deltas, and boolean parity
are not execution evidence. It
must not replace HyperFrames or cause a second full-video render.

Have HyperFrames translate the approved brief into `frame.md`, `storyboard.json`,
and `index.html`. Each declared variant must differ in all five dimensions:

- DOM/component structure;
- information hierarchy;
- layout archetype;
- animation choreography;
- content use case.

Changing a label, icon, color, border, or entrance direction does not create a
new structure. Select meaning-appropriate treatments across keyword typography,
UI focus/cursor annotation, process paths, comparison panels, step rails,
numeric/result emphasis, chapter transitions, PiP/local zoom, integrated IP
assets, and intentional quiet source footage. Do not force every category into
every video.

Follow HyperFrames' design-spec, video-composition, timing, seek-safety, layout,
and direct-child media rules. Keep layout transforms separate from animation
transforms. Use `npx hyperframes check`, representative multi-phase snapshots,
and Studio preview. Final motion must come from `npx hyperframes render` after
approval; FFmpeg may then mix or encode it but may not replace its creative work.

When `motion_quality.enabled=true`, request and validate renderer evidence for
every compiled render event, not only representative events. After the editable
project sources are final, build `renderer-project-manifest.json` with
`scripts/renderer_project_manifest.py`; any later project-source edit or added
source file invalidates it. Runtime evidence directories and files are excluded
from that source inventory. The project runtime must export
`renderer-export.json` from the actual painted DOM and one hash-bound
`keyframe-receipts/<event-id>.json` at `entrance`, `mid`, `pre_exit`, and
`post_exit`. The snapshot plan calls its held phase `midpoint`; the frozen
keyframe receipt schema calls the same phase `mid`.

Execute the Director-provided
`scripts/capture_hyperframes_runtime_evidence.py` request to create the runtime
export. It opens the local project with Playwright, resolves the browser through
`npx hyperframes browser path`, verifies the media reached each exact requested
time, and records painted DOM/source-state evidence. Keep project runtime
dependencies local and pinned; the capture uses `file://` with explicit local
file access so a range-incompatible ad-hoc HTTP server cannot silently leave the
video at frame zero. Missing Playwright or browser binaries produce
`action_required`, never an authored export. The receipt's logical
`animation_map` field is backed by the real
`npx hyperframes keyframes <project> --json` operation; do not invent an
`animation-map` CLI command.
After the four-phase runtime export exists, execute the companion
`scripts/build_keyframe_receipts.py` request. It runs strict check and keyframe
diagnostics itself, proves each render event owns at least one real motion
interval whose HyperFrames target selector was observed inside that event's
painted DOM root, and writes schema-valid hash-bound receipts. A simultaneous
global or other-event tween does not count. Hand-authored tool JSON or a
keyframe dump that does not cover the event cannot satisfy the gate.

For the explicitly approved QA-A/B/C short-canary adapters, load
`references/motion-editorial-v3-runtime.md#显式短样片验收适配-qa-a-qa-b-qa-c`.
Preserve raw CLI findings and crop observations; never relabel them as passes.
Current hash-bound source-reframe, browser-runtime animation, and shared-clock
evidence may satisfy only their narrowly defined checks. Build keyframe receipts
before downstream same-frame pixel parity; bind the exact raw candidate and
original threshold profile. Missing bindings remain blocking, including in
legacy Director consumers; this is not a production-default promotion.

Each receipt binds the exact project manifest, motion-design contract, recipe,
source media, target bindings, strict-check result, animation-map result,
renderer export, snapshots, and preview/render parity. Recompute visible text,
geometry, target and connector observations, clipping, caption overlap, source
state, and source-composited contrast from these artifacts. Post-exit must leave
no overlay or target geometry. Request JSON, screenshot filenames, and authored
pass booleans are not renderer evidence. Missing, corrupt, stale, midpoint-only,
or non-parity evidence makes the owning stage `action_required`.

This is a project-side export contract; it does not claim a new upstream
HyperFrames CLI or modify upstream source. Load `hyperframes-keyframes` only
when a selected advanced recipe declares that Skill requirement. This path is
`fixture_validated` until both current real canaries and the required user
creative review pass.

Fix project-specific optical alignment, connector endpoints, crop focus, and
content density in the generated HyperFrames project. Review the held midpoint
at full frame size as well as entrance/exit phases; automated overflow checks do
not prove optical balance. Reduce a panel whose useful content occupies only a
minor part of its surface unless the empty region is an intentional, evidenced
quiet zone. For every generated human or personal-IP visual, also inspect the
full-size source and close crops of both hands before integration. Require the
intended limb count and continuous shoulder–elbow–wrist–hand topology; reject
extra, duplicated, fused, detached, or ambiguously connected limbs even when the
thumbnail looks acceptable. Do not modify the upstream HyperFrames Skill for one video's CSS or
SVG tuning. Escalate upstream only when the same defect reproduces in a minimal
composition and belongs to its renderer, Studio, lint, check, or snapshot
contract. Likewise, fix caption grouping in this Skill's video-use bridge;
change upstream video-use only when its owned transcript, EDL, mapping helper,
or cut renderer is demonstrably wrong outside the adapter.

Any visual that claims a route, branch, comparison, dependency, or flow must
declare a connector contract in the Storyboard: required relation count,
from/to semantic nodes, and the intended attachment edge. Require one held
full-frame snapshot per such event plus a per-event geometry review confirming
the observed count, attached endpoints, optical alignment, and absence of
clipped paths. Boolean pass claims are insufficient: require a hash-bound
`browser_dom_geometry_v1` receipt with node boxes, path endpoints, attachment
edges, canvas dimensions, and a maximum eight-pixel endpoint tolerance that the
Director recomputes. A single line that reaches only one of several declared
targets is incomplete even when HyperFrames reports zero overflow.

Any effect that claims to focus, highlight, call out, or overlay a region of the
source picture must also declare a `target_region_contract`. Bind target IDs,
the active render selector, active source/output window, minimum useful-content occupancy, tracking
mode, and hash-bound entrance/midpoint/pre-exit source-state frames. Do not let
an event's broad spoken interval force its geometry to appear before the target
UI state exists; motion snapshots use the narrower active geometry window.
Static or scene-bounded geometry that crosses a visible source-state change,
an empty highlight region, an orphan line, or a target with too little useful
content is blocking. Use a shorter scene-bounded window or explicit keyframed
tracking instead of leaving a stale box on screen.
The same geometry receipt must record each target's overlay box and useful
content box; the Director recomputes intersection occupancy instead of trusting
`minimum_observed_useful_content_ratio` or pass booleans.

For every non-quiet overlay, compare the held midpoint with the same source
state after the overlay exits. Store foreground color, panel color/alpha, and
overlay box in `composite_contrast`; recompute the worst representative
source-composited contrast and require at least 4.5:1. HyperFrames' internal DOM
contrast check does not prove readability over the underlying video.

Keep sample and full projects separate. The approved 60–90 second sample lives
at the configured sample project; the final composition must be authored in a
different full-duration project, cover at least 95% of the video-use EDL output
duration, and carry a ten-category `visual-vocabulary-audit.json`. Every category
must be selected with event evidence or rejected with a content-specific reason.
