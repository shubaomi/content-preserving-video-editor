# Autonomous Pre-Publish Delivery and Cover

## Completion target

In autonomous mode, produce one complete pre-publish package before asking for aesthetic feedback:

- verified final video with original speech, sentence captions, appropriate motion, SFX, and optional ducked BGM;
- platform cover;
- editable project and source plans;
- QA and source-coverage report;
- concise title, description, and platform-copy suggestions; in the WeChat Channels **short-title field only**, replace Chinese or ASCII commas with a space (or rephrase). A question mark need not be removed if the current field accepts it; do not strip punctuation from body or cover copy;
- asset and model provenance.

Do not pause for routine choices such as card side, animation family, SFX family, visual density within profile limits, or which approved photo best fits a cover. Make the choice, validate it, and continue.

When the project requests a standing manual-posting handoff, apply it after **each full edit**, including local editorial cuts outside the Director CLI, without asking again. Samples and explicit video-only deliveries are exempt. Put one verified upload master, recomposed covers for the target slots, separate paste-ready title/body/topics for each platform, and a short file-to-field guide in one episode-local folder. Check the master against the reviewed file by hash, open the cover variants at thumbnail size, and check field-specific copy. Keep raw media, clean alternatives, private evidence and working files outside. This is a local draft for review, not a portable release pack, platform draft, privacy clearance or permission to publish.

## Hard gates

Ask only when continuation requires one of these:

- no authorized identity/photo reference exists;
- a semantic deletion exceeds the configured preservation boundary;
- private or sensitive material may be exposed;
- a paid service, upload, publication, or external side effect lacks authorization;
- two interpretations would create materially different messages or legal/reputation risk;
- automated validation still fails after the repair budget.

## Repair budget

Run up to two targeted automatic repair passes for failed checks. Repair only the failing dimension: text, identity drift, occlusion, timing, audio level, decode, or missing asset. Do not redesign successful parts. If a noncritical cosmetic warning remains, deliver the candidate and disclose it.

## Render strategy for long videos

Do not send a multi-minute source video through expensive HTML screenshot capture merely because the preview is authored in HyperFrames.

- Use HyperFrames for the editable full preview and for graphics timing.
- For videos longer than three minutes with sparse overlays, render a transparent graphics layer without the base video, then composite it with the clean base using FFmpeg.
- Prefer FFmpeg-native still-image fades, captions, audio mixing, and simple overlays when they are visually equivalent.
- Reserve full-frame HyperFrames rendering for dense motion or effects that cannot be reproduced reliably by composition.
- Render affected intervals first, then run the final pipeline without waiting for another aesthetic approval in autonomous mode.
- If a render is expected to be slow, keep a progress/status artifact and make the output resumable; do not appear stalled or restart completed work.

## Cover policy

Generate a cover by default after the edit's core story is known.

Default cover direction for a personal creator:

- use one authorized frontal real-person photo plus up to two complementary angle/body references;
- regenerate the person inside a new topic-specific scene rather than pasting a cutout onto a generic background;
- preserve recognizable face shape, age, skin tone, hairline, eyes, nose, mouth, and natural proportions across the references;
- use a cinematic movie-poster composition, dramatic but credible lighting, strong depth, and one clear focal point;
- connect the environment and props to the actual video topic;
- use a short hook, normally 4–10 Chinese characters plus an optional small product label;
- keep the face and hook readable at thumbnail size;
- avoid clickbait expressions, fake product claims, unrelated sci-fi decoration, excessive UI fragments, and visual styles that conflict with the creator profile.

Generate the poster artwork without text first. Add exact Chinese copy locally after the likeness, topic scene, and composition pass. Direct photographed-pixel compositing is a disclosed fallback for an explicit no-regeneration requirement or unavailable generation, not the default movie-poster method.

The video's hand-drawn IP style is optional for covers. Use it only when the topic or series identity benefits; do not force it when a real-person cinematic poster will perform better.

## Cover variants

Deliver one promoted cover. When enhanced editorial production is enabled,
generate two internally reviewed candidates with different communication
strategies and template families, then promote only the editorial recommendation.
Do not deliver both as platform duplicates or claim an expected performance
winner without publishing data. Deliver the same selected design in the [requested upload-slot ratios](adaptive-aspect-layout.md#platform-covers); 9:16 is a fallback, not a substitute for a required horizontal slot. Keep the face and
title inside a center-safe region that survives list/grid crops.

Store per-video covers under the video's `covers/` directory. Promote a reusable series cover to shared assets only after approval.

For an **explicitly requested series**, keep recognition cues stable (such as the series name, byline or issue number), but choose a question and an authorized image that this episode actually answers. Track issue and chapter separately when they differ. At the smallest intended thumbnail size, inspect each delivered crop: can the viewer read the hook and see the action it refers to? Recompose rather than cutting that action off. An editorial question is not a character's quotation; do not format it as one unless the source supports it.
