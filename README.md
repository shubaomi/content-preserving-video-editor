# Content-Preserving Video Editor

This repository is the source of the preservation-first Director Skill. It
coordinates video-use, HyperFrames, FFmpeg, optional providers, human approvals,
QA, and one Universal MP4; it does not vendor or replace upstream Skills.

For edits that need original music, ambience or effects, see the
[GPT Sound workflow](references/bgm-provider-cascade.md) and
[audio acceptance checks](references/quality-gates.md#audio). The host runs
Sound separately; the standalone CLI does not invoke the plugin.

The approved [camera-first editorial motion v3](references/motion-editorial-v3-runtime.md)
adds default-off schema-15 integration for real-product and professional-software
directions. Keeping the EDL unchanged needs no hook approval; inserting a real
excerpt still requires exact short-preview approval and an isolated variant.
WP3 integration does not authorize full rendering, publishing, or production defaults.

Reference-led creative direction and personal-IP editorial guidance are described
in [`references/reference-led-ip-direction.md`](references/reference-led-ip-direction.md).
The [2026-10-02 research](references/open-source-video-research-20261002.md)
compares Hypit, FunClip, Auto-Editor, OpenCut and OpenTimelineIO against existing
capabilities. Hypit is an independently installed optional tool, not a Director
backend. The approved [IP content loop v1](references/ip-content-loop-v1/runtime-guide.md)
adds default-off evidence-bound editorial sidecars, same-master platform metadata,
and offline cross-publication learning candidates. It does not authorize publishing
or claim validated business results. The immutable design and separate approval
receipt are retained under `references/ip-content-loop-v1/`.
See the [local recovery record](references/operations/recovery-20261002.md) for
the restored checkout and Codex Skill paths.

Creators do not need to memorize the command sequence below. The normal Skill
entry is a one-batch guided intake: provide (or be asked once for) the source
path, identity/rights, sample-or-approved-resume choice, optional HongRun
Profile, and optional manual-NLE package. The Director detects the actual video
format and generates IDs, titles, publishing copy, canvas, resolution, and frame
rate from evidence. See
[`references/guided-intake.md`](references/guided-intake.md).

When the optional layered manual-NLE handoff is enabled, each package contains
a project-specific Chinese Jianying Desktop import guide with blank-project UI
screenshots. See
[`references/manual-nle-handoff-v2/jianying-import-guide-zh.md`](references/manual-nle-handoff-v2/jianying-import-guide-zh.md).

Schema v13 also contains a separate default-off Jianying native-draft adapter.
Its currently integrated route generates only a frame-exact plan, Chinese
status/usage guide and target-free install proposal; isolated synthetic fixtures
do not prove real Jianying compatibility. Draft-store installation and the real
45–60 second open/edit/export canary remain separately gated. WP4 now supplies a
standalone install/rollback boundary for one fixed target inside a marker-bound,
project-local synthetic test store. It never enumerates sibling drafts and
cannot address a real Jianying store. Real short-project installation, opening,
editing and export remain WP5 and require another explicit approval.
For `layered_reconstruction`, `video.base` contains one clip per EDL output
range; explicit gaps remain empty. Because `clean_a_roll` is already conformed
to the output timeline, synthetic native records derive each base source-in
from that clip's output start. Event-local motion/SFX assets start at source
frame zero. Package validation re-parses the source plan, fallbacks and every
JSON record, and any optional-adapter failure leaves an `unavailable` receipt.
See [`references/jianying-native-draft-v1/README.md`](references/jianying-native-draft-v1/README.md).
The approved WP4-only boundary is documented separately in
[`references/jianying-native-draft-v1/wp4-install-boundary.md`](references/jianying-native-draft-v1/wp4-install-boundary.md).

## Local setup

Use Python 3.11–3.13 and the compatible tools in
`references/environment-manifest.json`.

```powershell
python -m pip install -r requirements.txt
python scripts/director.py doctor --out doctor.json
python scripts/director.py init-project --root E:\Videos --video-id demo --source E:\input.mp4 --preset auto
python scripts/director.py preflight --project E:\Videos\demo\project.yaml --out preflight.json
python scripts/director.py run --project E:\Videos\demo\project.yaml --until sample_qa
python scripts/director.py next --project E:\Videos\demo\project.yaml
```

Doctor and preflight are read-only. Paid/provider, interactive review, event
cache, preference, feedback, audit, and release-pack paths are optional and
disabled by default. See `SKILL.md`, `references/config-schema.md`, and
`references/quality-gates.md` before enabling them.

`run --until sample_qa` means “advance toward the sample gate”; a new project
normally pauses first for real video-use transcript/EDL evidence, an LLM semantic
brief, or a HyperFrames project. This is an `action_required` handoff, not a
synthetic automatic result. Use `next` to see only the current owner, instruction,
expected output, and resume command. A stage marked `contract_ready` has policy
and requests but not yet a produced audio or cover asset.

## Validation

```powershell
python -m compileall -q scripts tests
python -m unittest discover -s tests -p "test_*.py"
python scripts/fixture_acceptance.py --fixtures tests/fixtures/acceptance-scenarios.json --out references/validation/six-fixture-acceptance.json
python scripts/current_golden_regression.py --fixtures tests/fixtures/acceptance-scenarios.json --policy tests/fixtures/current-golden-policy.json --out references/validation/current-golden-regression.json
```

Passing fixtures do not approve aesthetics, personal likeness, paid-provider
availability, real-platform performance, or publication. Those remain explicit
human/external gates.
