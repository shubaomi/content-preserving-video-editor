# Existing Edit Polish Mode

Use `workflow.input_mode: polish_existing` when the input has already been edited in Jianying/CapCut or another NLE, already contains subtitles/BGM/transitions/cover material, or has already been published.

Current automation status: `implemented` for hard-caption/subtitle-stream detection, conservative embedded-mix handling, transient SFX candidates, monotony analysis, transcript-anchored enhancement planning, incremental baseline-audio reuse, and variant verification. The workflow deliberately does not claim source separation or certain music classification from energy alone.

## Preservation contract

- Treat the supplied master as the baseline and preserve it unchanged.
- Do not recut, reorder, retime, retranscribe, replace music, replace captions, or replace the cover by default.
- Do not stack a second subtitle layer over burned-in captions.
- Keep the existing mix unless measurement finds speech masking, clipping, or a clear defect.
- Create a new polish variant and retain direct comparison with the baseline.

在既有剪辑单标明基版文件及完整 SHA-256、审看或批准状态、本次叙事目的、保留与改动区间（注明帧率及起止口径）。“同秒数”或“最新”不能决定基版。哈希不符、分支不明或目标冲突时停止套用，保留原件和现有批准记录。

只换平台、外置封面或发布文字：沿用符合条件的同一母版和获准原画，核对交付文件与已审母版哈希；不重渲染、不转码，不把包装变动当成作品获批。烧录文字、内嵌封面或片内音画变化不属于只改包装。

局部改动另存新版本；能安全复用时保留未改区间，核对复用段边界及时间戳，复看接点前后、字幕与音效落点、首尾和受影响的下游时间码。变更叙事目的、人物与因果、顺序、全局时基、画幅或全片混音，或影响无法限定时，整片重新审看；重审不等于重渲染。新版本不继承批准，不减免既有全片验收。未通过则撤下候选，恢复指向上次已核版本；无已核版本就留待审。

## Low-cost diagnostic first

Before authoring, inspect metadata and sample frames. Determine, with explicit confidence:

- orientation and effective aspect ratio;
- presence of burned-in captions or a subtitle stream;
- likely continuous BGM and existing SFX/transitions;
- chapter changes and long visually repetitive intervals;
- existing cover availability and whether it is usable;
- privacy, rights, and platform-safe-zone risks.

Reuse embedded subtitle streams, sidecar files, or project exports when available. Run local STT only when timing/content cannot otherwise be recovered; do not default to cloud transcription.

## Enhancement budget

Default adaptive scope for a 3–10 minute existing edit:

- an advisory 3–7 semantic attention events per minute, with 7/minute as the default ceiling rather than a quota;
- use micro, meso, and macro events rather than one repeated card;
- generate 0–2 topic images only when an abstract idea cannot be clarified by footage, typography, or annotation;
- reuse existing BGM and most SFX;
- keep the existing cover unless it fails identity, readability, ratio, or topic-fit gates;
- allow one targeted repair pass.

These are review ranges, not quotas. Fewer enhancements are correct when the existing edit already communicates well.

## Visual routing

- Prefer cursor focus, crop/zoom, underline, arrow, small pull quote, progress marker, or picture-in-picture.
- Keep one primary explanatory visual per beat.
- Avoid covering existing burned-in captions, faces, gestures, or important source content.
- Use topic IP images only as integrated picture-in-picture, split panel, mask reveal, or transparent components; do not paste a full-screen white image inside continuous footage.
- Match the existing video's design tokens rather than forcing a new theme.

## Audio routing

- Detect or infer existing music before adding any bed.
- Do not add a second BGM track.
- Sound no more than 35% of visual events and 6 SFX/minute by default; skip it when the source already has an equivalent sound or the cue risks masking speech.
- Measure speech dominance and clipping; do not remix solely because the original settings differ from a generic preset.

## Cover handling

- Treat the original cover as an input asset under `source/cover/`.
- Keep it by default.
- Put generated or revised covers under the project-level `covers/` directory.
- Rebuild only when identity, text, topic, aspect, or crop QA fails.

## Deliverables

- untouched baseline master;
- polish candidate;
- enhancement beat list with implemented/skipped reasons;
- baseline-versus-polish snapshots;
- newly added asset/SFX manifest;
- QA report and final decode evidence.
