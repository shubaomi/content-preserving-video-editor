# Editing Backend Policy

The workflow owns preservation policy. Backends provide evidence or execution primitives; they do not decide what meaning may be removed.

## Baseline

- Make video-use the required owner of the word transcript, EDL, cut timeline,
  output remapping, and edit validation. A cached local Faster-Whisper result may
  be adopted only through a hash-recorded schema conversion that changes no text
  or timing; provider choice does not transfer ownership back to this Skill.
- Preserve the raw transcript, cleaned transcript, and backend metadata.
- Cut speech on word boundaries, usually with 30–200 ms context padding.
- Add about 30 ms audio fades at new cut boundaries.
- Extract or encode segments once where practical, then concatenate. Avoid needless double encoding.
- Shift overlays to the output timeline and apply subtitles last.
- Review waveforms and adjacent frames at every new cut boundary.

## Tutorial continuity and retention

When viewers are meant to follow a task, the full edit is a lesson, not a
trailer. Keep most of the source, in teaching order, at normal operation speed.
Treat setup as content if the viewer needs it (e.g. creating a task, choosing a
folder or entering a prompt). Keep the real tool interface: the instruction,
control and pointer, before-state, action, first visible response, explanation
and verification. For mixed tutorial/product footage keep both the workspace
and its output readable; a presenter inset, screenshot or recreation cannot
replace the actual operation. Mask unrelated private regions locally. Prefer a
landscape master if a vertical crop hides controls, and check phone legibility.

Cut only verified idle middles, clear false starts or exact repeats within
scope. Silence while typing, reading feedback, navigating or debugging is
not idle. Check speech, pointer and picture before/after; leave a beat on both
sides of a shortened wait, label it if needed, and never imply instant results.
If the check is inconclusive, keep the passage. Existing deletion approval
thresholds still apply. A sample approval settles treatment, not compression
ratio. An optional short recap is a separate deliverable.

Before export, compare source and edit durations, retained percentage and
removed ranges/reasons; map each teaching step to its actual output time.
If most source content is lost or a viewer cannot reproduce a step without
guessing, restore it or obtain explicit approval for a condensed version.
Verify the rendered joins, first/last interaction in each step and legibility
of the real UI at target viewing size. Duration alone does not pass this gate.

**Trim the abandoned attempt, not the idea.** Read and listen to both sides of
a restart. When the speaker abandons a clause and restates the same point more
clearly, join the previous complete thought to the intact restart at natural
breaths. Do not remove a qualification, example, deliberate pause or unique
step to make speech sound polished. Review the actual join at 1x, including
pronoun references, word endings, expression and the remapped captions. No
caption from the discarded take may linger across the cut.

**Let the recorded window be the main picture.** When the capture already
contains the app, do not shrink it into another simulated workspace or reserve
a permanent brand rail. Start with the full window; mask only unrelated private
details. If a separate presenter track exists, use a small synchronized round
inset in a quiet corner (often top right); move or omit it if it hides a menu,
status, click or result. Never substitute a still or duplicate a baked-in face.
For mobile legibility, show where the target lives, then enlarge the real
control, typed text or feedback for the explanation, hold through the result
and return to context. Follow the instructional action, not every cursor move;
map the pointer with the same transform as the screen. Check the exported full
window, zoom, result and return at phone scale; simulation is not device QA.

## FunClip and FunASR

Use as an optional Chinese backend when product hotwords, multiple speakers, emotion/audio-event labels, transcript-selected candidate ranges, or local browser review are valuable. Its result is a transcript or candidate EDL. Under `preserve` mode, never execute a deletion merely because FunClip proposed it.

## Auto-Editor

Use only in analysis mode to propose silence, loudness, motion, or subtitle-based ranges. Save the command, thresholds, raw candidate ranges, and tool version. Cross-check each proposed removal against the transcript and screen activity.

Long silence, low motion, or missing subtitles are evidence, not permission to delete. Do not let Auto-Editor overwrite source media or directly produce the approved EDL.

## video-use

Load `/video-use` for every director run. Use its helpers and artifact contract
for word selection, segment extraction, output-timeline subtitle remapping,
per-segment fades/concat, overlays, subtitles-last composition, and final
boundary validation. Cloud transcription is not mandatory when a valid cached
word transcript exists, but a summary-caption file is never an acceptable
substitute.
