---
name: content-preserving-video-editor
description: Preserve meaning while editing talking-head, interview, tutorial, screen recording, product-demo and previously edited footage. Use for 剪辑视频、剪样片或完整版、字幕校对、口播与访谈包装、录屏教程、Vibe Motion 动效剪辑、产品宣传片、封面和多平台发布包, including real-interface demo planning without a recording, targeted revisions and final QA. Delegate timing to video-use and creative motion to HyperFrames. Do not publish.
---

# Content-Preserving Video Director

Act as the total director, not as a monolithic editor. Protect source meaning,
route each professional task to its owner, block weak artifacts, and deliver one
auditable pre-publish package.

## Choose the work before the tool

- **只要分析、文案或局部修改**：只处理所问部分。读现有工程、已批准范围和最新素材；给可定位的判断或修改，不因此运行整片、生成新肖像或重做已确认段落。
- **剪已有素材**：先检查录屏、同期人像和声音各自在哪条轨，谁是主画面，哪一段最容易剪断因果。不要把原始文件名、聊天摘要或项目引用当作实录证据。先走下方 intake，再按实际内容选择路线。
- **补配乐、环境声或音效**：先听原片，按[GPT Sound 创作与混音](references/bgm-provider-cascade.md)决定哪些地方需要声音、哪些保留原声或留白。需要新生成时默认用宿主 Sound 插件，不自动换服务。验收以实际混音和导出文件为准。
- **没录片但要演示真实产品**：从实际界面取证，再排脚本、操作与反馈。示意可以解释原理，不能代替实测。纯原创、故事预告或独立图解优先交给可用的 `ai-video-director`，不为同一成片串联两个导演。
- **实录中补一镜**：本 Skill 保留剪辑时间线，只委托缺的画面。给出输出帧率、插入帧、帧数、安全区与原声安排；核对返回镜头和交接单的哈希与区间，回放入点、落点、出点。解说、字幕与音效各保留一个来源；示意不冒充操作证据。
- **已有明确约定的独立本地工作流**：先核对项目、系列、授权范围和异常条件。只在该流程已独立获准时沿用其样片或直剪约定，仍做内部抽检、成片复核和约定交接。不把它当成 Director 的批准或失败时的绕行路径；未获准时按下方 Director 门禁执行。

Before deciding a cut or generating shots, use the [editorial pass](references/section-direction.md) on the actual material. Resolve the strongest plausible misunderstanding, not just the most attractive frame. In the existing notes keep one compact decision: **what must survive → where it is proved → which treatment wins and why → what to replay in the export**. No new form for the user.

做动效包装、参考片迁移或改善节奏和质感时，粗剪后、锁定语义与分镜前读 [Vibe Motion · 从原声到动作](references/vibe-motion.md)。先找能证明观点的变化，再排声音与视线。录屏放大前按该文用 `focus_run.py` 试算同一操作和反馈能否同框。只剪错句、校字幕或打包时不主动加戏。

## Non-negotiable roles

- Let this Skill own preservation policy, orchestration, personal IP/Profile,
  cover and publishing assets, platform adaptation, QA, and delivery.
- Load `/video-use` for media analysis, word transcription, EDL, edit timeline,
  cut/audio boundaries, output-timeline subtitle mapping, and edit correctness.
- Load `/hyperframes`, `/hyperframes-core`, `/hyperframes-creative`,
  `/hyperframes-animation`, and `/hyperframes-cli` for creative direction,
  design tokens, motion storyboard, distinct visual structures, Studio editing,
  checks, snapshots, and actual motion rendering.
- Use FFmpeg only for final composition, audio mix, encoding, full decode, and
  genuinely simple visually equivalent primitives.
- Treat OpenCut or another NLE only as an optional human-facing finishing surface.
  Do not require it, automate it, or claim MCP, Editor API, CLI, or headless
  rendering capabilities. Keep the automatic master immutable during handoff.
- Never use PIL static text cards plus FFmpeg translation as a substitute for
  HyperFrames. Never call a HyperFrames preview the final motion render.
- Never let a project script hardcode the full video's captions or motion-event
  list. Store semantic decisions in evidence-backed JSON artifacts.

Read [director-architecture.md](references/director-architecture.md) before
execution. Read [config-schema.md](references/config-schema.md) when resolving
configuration and [quality-gates.md](references/quality-gates.md) before QA.

## Reference-led and personal-IP direction

For a supplied reference video, a personal-IP improvement request, or iterative
creative corrections, read [reference-led-ip-direction.md](references/reference-led-ip-direction.md).
It adds evidence-led editorial guidance within the existing owners and gates;
it is not a new Director stage or permission to rewrite a recorded performance.
Read [open-source-video-research-20261002.md](references/open-source-video-research-20261002.md)
when selecting external tools. Hypit may be installed independently, but no
Hypit Director adapter is implemented or selected by installing it. Keep reference
analysis, source-preserving editing, and newly generated adaptations distinct.

The approved, default-off IP loop is described in
[ip-content-loop-v1/runtime-guide.md](references/ip-content-loop-v1/runtime-guide.md).
When `editorial_loop.enabled=true`, author the four evidence-bound sidecars after
reading the transcript and source frames; the Director projects them into the
existing promise ledger. Do not invent personal positioning or user confirmations.
Readiness is advice, not approval. Offline post-publish learning never changes the
Profile or authorizes publishing. Do not enable the feature silently for old projects.

## Start with one guided intake

需要从网页产品、前端构建或现成演示环境自动连续操作录制、制作实操视频时，先按[离线实操与反馈取证](references/live-product-capture.md)分流。由本 Skill 负责实录和最终时间线；可将回执交给 ai-video-director 排讲解镜头。

For a software product introduction without a recording, do not ask for a nonexistent MP4. The opt-in [real-interface pilot](references/software-product-demo-pilot.md) captures an authorized task and verifies its visible result. Its silent output is an **operation proof**, not a narrated promo. For a creative product sample, reuse that proof, authorized footage, or authorized stills explicitly presented as a state comparison, and follow [product motion and audio acceptance](references/product-motion-acceptance.md) with HyperFrames. Neither route adds a Director stage or authorizes a full render. A description alone supports a script/shot list, not proof of a working product. Existing recordings still go through the intake below.

For creative product promos (not silent operation proofs), resolve overview versus feature spotlight and map the in-scope user tasks with the [shot and voice cards](assets/product-promo/shot-and-voice-cards.md) before locking choreography. Select, adapt, or skip a card according to the actual product, available evidence and voice; verify scope coverage against the exported sample under the product acceptance guide. Cards are editorial templates, not runtime recipes.

For **every creative edit or generation route**, including a promo without a source recording, apply the [whole-film and section direction](references/section-direction.md) after inspecting the available evidence and **before** creative capture, asset generation or shot design. Write the film outline first, then choose how each section serves its viewer question. For a local revision reuse the outline and revisit the affected sections and joins. Do not turn one approved treatment into a whole-film default.

For interview/podcast edits or added dialogue in recorded material, use [interview context and speaker continuity](references/interview-context-and-voice.md) when choosing scope, writing an opening, and reviewing its return to the original conversation.

For mobile delivery, plan the [playback safe area](references/adaptive-aspect-layout.md#mobile-playback-review) before placing persistent headers, speaker panels, teaching graphics or captions. Check the exported sample and final master with feed navigation visible; for stacked interviews also review reading order at thumbnail and phone size. Cover crops are separate: use the [cover variants guide](references/autonomous-delivery-and-cover.md#cover-variants) for series copy and the actual upload slots.

For the approved, opt-in camera-first A/B direction, read
[motion-editorial-v3-runtime.md](references/motion-editorial-v3-runtime.md).
Schema 15 keeps this route disabled for existing projects. ME-AMEND-01 separates
unchanged `preserve_order` from precisely approved `approved_duplicate`: keeping
the current EDL needs no hook approval; actual insertion still does. Never claim
a middle-window style sample proves the opening. No full-render or production-default
permission follows from WP3 integration. Source/quiet decisions are valid; do not
add decoration to meet an event quota.

Do not require the user to remember a long invocation prompt. When a user says
they have a video to edit, reuse every answer already present in the request or
current project, then ask once for only the missing items in one compact batch:

1. absolute source-video path;
2. identity and rights declaration: `self`, `third_party`, or `generic`, plus
   separate confirmation of editing authorization and, when a publishable
   delivery is requested, publication authorization;
3. desired execution point: analyze only, create a sample first, or resume a
   full render that already has a current sample approval;
4. for eligible HongRun self-recorded portrait footage, whether to opt in to
   the current HongRun Profile/portrait-brand direction;
5. whether the expanded layered manual-NLE package is also needed. The normal
   automatic delivery already includes the standard editor-neutral repair kit;
   do not ask the user to opt in to SRT/ASS/caption-free-candidate delivery.

For every **full edit with a manual publishing package**, including local edits outside the Director CLI, apply the [five-platform copy and acceptance checklist](references/manual-publishing-copy.md) before calling delivery complete. The default copy destinations are WeChat Channels, Douyin, Xiaohongshu, X and YouTube; an explicit project/user selection wins. This expands local text deliverables, not media exports or publication authority. Samples and video-only deliveries are exempt.

Whenever writing or revising platform copy, even for a single post, use the [author-voice edit and platform read-through](references/manual-publishing-copy.md#作者口吻与分平台复读). Treat generated metadata as leads, not finished copy; do not require a new render or a full multi-platform package for a copy-only request.

For series publishing copy, read the project's series and platform conventions first. If the author has fixed an opening sentence, start the **body** with it verbatim (not the short title); nothing, including a hook, precedes it. Follow the agreed paragraph order with scenes and questions from this episode. Verify the saved copy against the exact opener and approved topics before handoff. Keep the literal wording in the project's instructions, not in the shared Skill; do not transfer it to another platform or series without direction.

For every Douyin post, write a standalone publishing title of **at most 20 characters** (our editorial cap, not a claim about every client). Count the exact copyable field, including spaces, punctuation, digits and Latin letters; check the saved recommendation and every alternative before handoff. If it is too long, keep the subject and main tension, move context to the body, rewrite and recount; never mechanically truncate. At project setup, set `content.douyin_title` (CLI: `--douyin-title`) if the project title is longer. Keep counts and field labels outside the title. This cap does not apply to the body, separate hashtags, cover text or WeChat Channels.

交付后只改标题或正文：只改指定平台的独立文案及必要清单，遇手改先保留原稿、另存候选。不要回写 `project.yaml`、`publish-metadata.json` 或启动 Director。核对标题、时间节点与已验母版，确认母版、字幕和工程状态不变。片内标题、字幕或声音有误则回到对应制作环节，不用发布文案掩盖片内错误。

For a Douyin series interview using this format, let the title carry this episode's concrete tension. Follow the series opener with one scene, the host's actual question and the author's perspective; a reader question should grow out of that scene. Close with the series byline, verified episode number and chapter title, then the agreed hashtags on their own line. Read title and opening together as one list preview: the second should add context, not repeat the hook. Do not substitute the WeChat Channels template.

Default title, `video_id`, publishing copy, cover copy, content-type detection,
platform target, and technical settings to automatic generation unless the
user overrides them. Do not ask the user to classify the video as talking head,
product demo, screen tutorial, interview, or mixed footage. Treat any supplied
type as a hint only; determine the effective input mode and content format from
media, transcript, scene, subject, UI, product/action, and existing-edit
evidence after inspection. Report the evidence-backed classification before
creative planning, and pause only when evidence conflicts with the identity or
rights declaration or cannot support a safe route.

In the Director, for a new or changed source, `sample_first` is the safe default and the only
route to a new full render. A request for direct full rendering is valid only
when the project already has a current, hash-bound sample approval and explicit
final-render authorization. Never reinterpret a preference for convenience as
permission to bypass the sample, aesthetic, likeness, rights, or publication
gates.

After the one-batch intake is complete, show a short intake summary with the
resolved source, identity/rights, requested execution point, automatic fields,
Profile choice, and delivery choice. Then proceed autonomously until the next
real user gate. Do not repeat answered questions after resume or context
compression. Read [guided-intake.md](references/guided-intake.md) for the exact
question and defaulting protocol.

## Resolve the project

Resolve configuration in this order:

1. Explicit project/profile paths in the request.
2. `project.yaml` beside or above the supplied video.
3. `.video-profile.yaml` in the project.
4. `PERSONAL_IP_PROFILE`.
5. Ask only if discovery still fails.

Keep one isolated directory per video. Keep reusable identity assets under the
profile `shared/` tree and video-specific assets inside that video's project.
Read [project-layout.md](references/project-layout.md) when initializing or
moving projects.

Load legacy project YAML through the versioned in-memory migrator. Never rewrite
an existing `project.yaml` merely to add defaults. New projects use project
schema version 15; migrated v1-v14 projects receive disabled optional adapters,
disabled manual finishing, disabled HongRun portrait-brand v2, and the current
preview/render parity tolerances in memory. Camera-first editorial motion remains disabled.

## Use the single entry

Run the director from the Skill root:

```powershell
python scripts/director.py init-project --root <videos-root> --video-id <id> --source <video> --preset auto
python scripts/director.py doctor --out <doctor.json>
python scripts/director.py preflight --project <project.yaml> --out <preflight.json>
python scripts/director.py run --project <project.yaml> --until sample_qa
python scripts/director.py resume --project <project.yaml>
python scripts/director.py status --project <project.yaml>
python scripts/director.py next --project <project.yaml>
python scripts/director.py review --project <project.yaml>
python scripts/director.py review --project <project.yaml> --interactive
python scripts/director.py apply-correction --project <project.yaml> --proposal <pending.json> --approved-by <name>
python scripts/director.py open-preview --project <project.yaml>
python scripts/director.py open-studio --project <project.yaml>
python scripts/director.py approve-sample --project <project.yaml> --approved-by <name> --publish-willingness yes|no|unsure --preference baseline|candidate|tie --review-reason <reason>
python scripts/director.py authorize-final-render --project <project.yaml> --authorized-by <name>
python scripts/director.py deliver --project <project.yaml>
python scripts/director.py import-metrics --project <project.yaml> --input <user-export.json>
```

`init-project` never overwrites an existing project. `doctor` and `preflight`
are read-only and never install tools, expose environment-variable values, or
approve a gate. Interactive review is default-off and loopback-only. When it is
explicitly enabled, Director generates short-lived in-memory session nonces;
users do not create, configure, type, or retain a key. The browser writes only
pending hash-bound proposals. A `file://` page may reach only
the explicitly enabled loopback proposal endpoint; CORS preflight never bypasses
Bearer, CSRF, project-path, or SHA-256 checks. Only `apply-correction` may append an
explicitly approved correction ledger entry.

The state lives at `<project>/work/director/director-state.json`. Resume with the
same `run` command. Do not manually assemble the legacy script collection.

When `action-required.json` appears, execute exactly the capability owner named
there, create the expected artifact, and resume. Do not bypass a stage by marking
it complete. A failed stage must retain its exact error and artifacts.

`inspect` must write `capability-inventory.json` and
`toolchain-compatibility.json`. Each capability records its owner, version,
dependencies, inputs, outputs, optionality, cache key, failure fallback,
configuration route, and actual maturity. Use only `documented`,
`director_integrated`, `fixture_validated`, `real_project_validated`, and
`production_default`. Never describe `documented` work as part of the one-shot
workflow, jump maturity levels, or promote fixture evidence as real-project
evidence. Do not silently
install or update video-use, HyperFrames, media-use, OpenCut, or Remotion.
The compatibility report must resolve all five required HyperFrames Skills
individually; one base `hyperframes` directory is not evidence that core,
creative, animation, and CLI contracts are present.

配对审片缺成品时先看 [样片对齐与字幕](references/director-preview-and-approval.md)。仅在已有本地样片且获准制作审片文件时，用 `prepare-sample-review --project PROJECT` 处理两侧，重新跑到 `sample_qa` 后再看；不因此批准全片。

Do not pass `--approve-final-render` or `--execute-external` until the 60–90
second sample and its aesthetic QA have passed and the user has approved full
rendering. When the user pauses rendering, keep all render stages disabled.
Record approval only through `approve-sample`; it binds the exact Storyboard,
aesthetic review, gate report, and, in Motion Quality mode, paired creative
review hash. The approving person must provide publish willingness and a
baseline/candidate/tie preference; agent and multimodal identities cannot author
that decision, and the approval needs a non-empty review reason. Any later sample or bound evidence change invalidates the
approval and requires another explicit review.

For P0 real-canary promotion, materialize each authorized 30–90 second canary
with `scripts/build_real_project_validation.py`. The builder derives media
metadata and every SHA-256 from files on disk, binds the current project config,
Git commit, and scripts/tests source-tree hash, and refuses to write a receipt
when any automated, multimodal, or named-user gate is incomplete or stale.
Landscape and portrait receipts remain separate; one passing orientation never
promotes the workflow by itself.

## Preserve content and select mode

Let the director detect `preserve` versus `polish_existing` from the project and
source evidence.

An explicit source declaration wins. Without one, do not silently default to
`preserve`: run the conservative existing-edit analyzer, cache
`input-mode-evidence.json` against source size, mtime, and SHA-256, and select
`polish_existing` only from strong evidence such as an embedded subtitle stream
or independently verified burned captions. Pixel-density heuristics may create a
review candidate, but must never suppress captions or select polish mode by
themselves because document, dashboard, and diagram text can look identical.
Select `preserve` when no verified marker is found. A changed source invalidates
the cached decision.

- `preserve`: remove only setup footage, true silence, and exact repetition by
  default. Require confirmation for semantic deletion longer than 5 seconds or
  continuous removal longer than 15 seconds.
- For a recorded tutorial, walkthrough or instructional product demo, default to
  the [tutorial continuity and retention check](references/editing-backend-policy.md#tutorial-continuity-and-retention).
  Approval of a short style sample does not authorize turning the full lesson
  into a highlights story.
- `polish_existing`: preserve the established picture and audio timeline. Add
  improvements incrementally; do not stack a second BGM or duplicate burned-in
  captions.

Silence, low motion, or missing subtitles are evidence, never deletion
permission. Preserve the source tail unless an explicit, reviewed EDL explains
its removal. Read [existing-edit-polish-mode.md](references/existing-edit-polish-mode.md)
for already-edited material and [editing-backend-policy.md](references/editing-backend-policy.md)
for cut rules.

## Enforce video-use captions and timeline

Require a video-use-compatible top-level `words` transcript. A cached local word
transcript may be adopted only as a schema conversion that changes neither text
nor timing and records hashes. Never adopt summary captions or broad ASR segment
text as the word transcript.

The director must not author an EDL and label it as video-use work. When an EDL
is missing, write an evidence-backed preservation request and hand the stage to
video-use. Then validate video-use ownership, source/range bounds, word-boundary
padding, audio fades, tail coverage, and deletion approval before continuing.

Require `media-analysis.json` with ffprobe inventory and at least three actual
video-use timeline views, plus `edit-correctness-preflight.json` bound to the EDL
and transcript hashes. After final composition, require a separate
`final-edit-correctness.json` bound to the universal MP4 hash, expected/actual
duration, every real cut boundary, and first/midpoint/final timeline views.

Map every retained word to the output timeline using the owning EDL. Preserve
spoken wording; allow only audited spelling or terminology corrections with
evidence. Never publish a summary or rewritten sentence as a subtitle. Group
mapped words into natural phrases instead of one-character flashes.

When pause-based grouping joins different meanings, author the optional video-use
`caption-semantic-groups.json` sidecar with exact word-occurrence IDs, semantic
group IDs and input hashes. This route enforces screen length/duration limits and
preserves word timestamps; it never inserts punctuation through a long-text
replacement. Use hash-bound `word_span_corrections` for audited short terminology
repairs without interpolation. See the three-gap runtime notes in
[motion-editorial-v3-runtime.md](references/motion-editorial-v3-runtime.md).

Sentence punctuation wins over pause-based incomplete-tail heuristics: a token
ending in `。！？.!?` closes that sentence even when its last spoken character is
`的`, `和`, or another connector. Use punctuation internally for segmentation.
Default the displayed style to `spoken_clean`: hide commas, full stops,
semicolons, and colons while retaining question/exclamation tone. Use `source`
or `none` only when the project explicitly asks for it.

Require `caption-sync-report.json` to pass sampled lead/tail timing and overlap
checks. Use 30–100 ms cut context and about 30 ms fades at new audio boundaries.
Keep transcripts cached and subtitles last in the edit stack. For source-first
or preservation work without a verified existing caption layer, `final_compose`
must burn the current video-use `master.srt` after the HyperFrames picture. Its
path and SHA-256 are part of the compose signature. A generated SRT sitting on
disk is not proof that captions reached the Universal MP4.

## Load the production contracts by stage

These are required instructions for the corresponding work, not optional background. Read from the Skill root; code paths remain relative to that root. For Director execution, load all applicable contracts **before** the first action they govern, including on resume. A summary below never substitutes for a contract.

1. **Before creative planning or any provider call:** read [governance, preview and approvals](references/director-preview-and-approval.md) for provider selection, rights, actual-cost evidence, production contract, brand and opt-ins. No implicit paid calls, installations or synthetic success.
2. **Before evidence acquisition, semantic decisions or motion:** read [source evidence, semantic planning and HyperFrames](references/director-evidence-and-motion.md). Bind each decision to the current timeline and protected regions. Quiet source can win; do not decorate to hit a quota.
3. **Before designing sound, covers or handoff:** read [audio, covers, final delivery, optional capabilities and legacy boundaries](references/director-delivery-contracts.md). Use this also for NLE/Jianying work, return QA, correction records and Skill implementation audits. No app-store discovery, upload or publication by default.
4. **Sample → full:** apply the [preview and approval contract](references/director-preview-and-approval.md) to the actual mixed, captioned sample and full sequence. Director requires sample QA, separate aesthetic review, current explicit approval, full storyboard/parity QA and exact final-render authorization. Never carry approval over changed evidence. Full decode and visual/audio checks must cover the actual final bytes, including material outside the sample.

## Review the export, not the plan

For a local MP4 with output-time SRT or a standard five-platform handoff run the [read-only review](references/manual-publishing-copy.md#本地只读复核) from this Skill root. Play the flagged windows with context, plus the opening, highest-risk cuts, every distinct layout and the actual ending. Resolve discrepancies against the source, not against the tool. Report separately what was measured, what was watched or heard, and what still needs the author's judgment. No check implies permission to publish.
