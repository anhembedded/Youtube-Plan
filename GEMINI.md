# YouTube-Plan - Project Context & Agent Guidelines

Welcome to the **YouTube-Plan** workspace. This repository manages the plans, decisions, research, and workflows for building and launching a new content channel.

@[constitution](.agents/rules/constitution.md)
@[project-context](.agents/rules/project-context.md)

## 1. Quick Project Context
- **Owner**: Solo project owner (`Nathan Tran`). Approves every gate and Tier C item alone.
- **Goal**: Validate a niche with short vertical videos on YouTube Shorts and Facebook Reels (TikTok dropped, D-046), then get the YouTube channel into the Partner Program with a repeatable workflow; long-form video after the channel earns (D-012, Clarify 2.0). The owner lives in Vietnam: only YouTube is confirmed to pay (Clarify C8).
- **Content Direction**: Stories remade with original scripts and AI voice narration; the niche is open (`Docs/Niches/README.md`). No re-uploading of anyone's footage.
- **Workflow**: Follow the owner's framework: *Clarify -> Discover -> De-risk -> Plan -> Implement -> Validate*.
- **Authoritative Docs**: Scope and requirements live in [Clarify](Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) and [Approach](Docs/Project-Management/Initiation-phase/Approach.md). Across the entire project, `Research/` folders hold unofficial exploratory studies/options, whereas approved specifications and principles extracted from research live in separate official directories with an ID index and links back to `Research/` ([`Discover/Frameworks/README.md`](Docs/Project-Management/Initiation-phase/Discover/Frameworks/README.md) at the project level; [`Docs/Niches/<niche>/Channel/README.md`](Docs/Niches/AMN-8_Museum-Object-Stories/Channel/README.md) at the niche level).
- **Media Storage (`D-253`)**: Do not commit new heavy media (`Videos/`, `Evidence/`, `Docs/Resources/Audio/`) to Git. Store master media off-Git (Google Drive / local) and commit `media-manifest.json` (SHA256). Exceptions kept in Git: `Docs/Resources/Fonts/`, `tools/vidkit/tests/regression/golden/`, `Docs/Niches/*/Channel/brand-kit/` (`<= 25 MiB/niche`), and `visual-references/` (temporary). Replaces the media-storage rule of `D-028`.
- **Visual Best Practices (`visual-references`)**: Every niche maintains owner-approved visual design plates, anti-patterns, and sample JSON/scene templates under `Docs/Niches/<niche>/Channel/visual-references/` (`README.md` index `BP-nn` + `samples/` subdir; legacy `AMN-13` paths `Channel/Best-Practice-Visuals/` and `Channel-vi/Visual-Style-and-Workflow.md` follow the same role). Storyboarding, scene building, and video review skills must always check that niche's `visual-references/README.md` first and log newly approved visual benchmarks there.

## 2. Rules & Customizations
Detailed project rules and guidelines are maintained in [.agents/rules/](.agents/rules):
- **Constitution**: [constitution.md](.agents/rules/constitution.md)
- **Image Generation**: [image-generation.md](.agents/rules/image-generation.md) *(Default: Owner generates; assistant outputs prompt + reference image paths — generates a named batch only when explicitly delegated by the Owner)*
- **ElevenLabs Audio**: [elevenlabs-audio.md](.agents/rules/elevenlabs-audio.md) *(`eleven_v4` only, acting-only tags, `eleven_music_v2_5` instrumental, Tier C credits)*
- **Document Rules**: [document-rules.md](.agents/rules/document-rules.md)
- **AI Glossary**: [ai-glossary.md](.agents/rules/ai-glossary.md)
- **Project Context**: [project-context.md](.agents/rules/project-context.md)

Workspace skills are available in [.agents/skills/](.agents/skills).

## 3. Starting a session
The owner creates `.agents/HANDOVER.md` when transferring work between AI assistants. If it exists, read it first; its absence is normal.

Before acting on a request, find where the work stands: read `Docs/README.md` §1 (Next, Waiting for the owner) and the `## Resume` section of every task marked 🟡 In progress under `Tasks/`. When the owner asks what to do next or to continue, continue from the next action of those Resume sections, using the skill that covers it (a video step: the skill of its layer, see the layer table in `.agents/skills/epic-planner/SKILL.md` §3). Before ending a turn that leaves a task unfinished, update its Resume section (last verified result, unchecked criteria, blocker, next action); the guard fails an in-progress task that has none.
