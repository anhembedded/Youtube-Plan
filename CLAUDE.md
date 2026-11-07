# YouTube Plan — instructions for Claude

This repository is the project-management record of a content channel: stories remade with an original script and an AI voice. Strategy (D-012, Clarify 2.0): validate a niche with a test batch of short vertical videos cross-posted to TikTok, YouTube Shorts and Facebook Reels (`Docs/Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md`, the same for every niche); earn on YouTube, the only platform confirmed to pay a creator living in Vietnam (Clarify C8); long-form video only after the channel earns. It holds plans, decisions, research and tracking, and the media of each video (images, clips, voice, the final cut) in its video folder, each file under 50 MiB (D-028); never product code.

The AI rules, skills and templates live in `.agents/` and are shared with other assistants (`GEMINI.md`). `.claude` is a symlink to `.agents`, so Claude Code finds the same skills and rules.

@.agents/rules/constitution.md

## How the work is organised (accepted in Tasks/proposal/PRO-001.md)
- **Two levels.** The project lives in `Docs/` (Clarify, Approach, Discover, De-risk, Plan, project decisions; index `Docs/README.md`). The work lives in `Tasks/` (proposals, epics, tasks; board `Tasks/README.md`).
- **Flow.** New scope or unclear value → a proposal `PRO-nnn`, accepted by the owner. Several steps with one outcome → an epic `EPIC-nnn` (`.agents/skills/create-epic/SKILL.md`). One clear step → a task. Doing any task → `.agents/skills/execute-task/SKILL.md`.
- **Niches.** Each candidate niche has its own folder `Docs/Niches/<niche>/` (its `Niche.md`, its own documents, `Videos/<topic>-<year>/`) and its own Discover epic, so a niche can be dropped and another started without touching it. Shared frameworks stay in the gate folder; niche criteria and the ten evidence areas DA-1 to DA-10 live only in `Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md`. A niche's Discover runs with `.agents/skills/discover-niche/SKILL.md`. Index: `Docs/Niches/README.md`.
- **Gates.** Clarify, Discover, De-risk, Plan, Implement, Validate (`.agents/skills/Project-Manager/references/framework.md`). Only the next gate is planned in detail.
- **Decisions.** A choice between alternatives → a decision record `D-nnn` in `Docs/Decisions/`, logged in `Docs/README.md` §4. Tier C needs the owner.
- **Every statement** is a Fact citing a source ID (`SRC-n`, `Docs/README.md` §7), an Assumption (`A-n`, logged in §6) or an Open question (`Q-nnn`, §5). Rules: `.agents/rules/document-rules.md`. Whenever you search for, read or weigh information, think through `.agents/rules/data-quality.md` at the level its kind of information needs; it shapes your labels and scores and produces no report.
- **Evidence.** A spike or task is Confirmed or Done only with real artifacts or the owner's own measurements. A blueprint written by an assistant is "Blueprint ready", never "Confirmed", and an estimate is never written as a measurement.
- **Delivery.** No pull requests (owner's decision, 2026-11-02). Commit and push straight to `main`. Project documents and the board change in the same commit as the work.

## Starting a session
Before acting on a request, find where the work stands: read `Docs/README.md` §1 (Next, Waiting for the owner) and the `## Resume` section of every task marked 🟡 In progress under `Tasks/`. When the owner asks what to do next or to continue, continue from the next action of those Resume sections, using the skill that covers it (a video step: `produce-video`). Before ending a turn that leaves a task unfinished, update its Resume section (last verified result, unchecked criteria, blocker, next action); the guard fails an in-progress task that has none.

## Before finishing any change
Run `python3 .github/scripts/status_page.py` (regenerates `Docs/Status.md`), then `python3 .github/scripts/check_docs.py` and fix every finding; the same check runs on every push to `main` (`.github/workflows/docs-check.yml`). Then do the checks it cannot do, by reading (framework §5). Validate each Mermaid block you change (`.agents/skills/execute-task/references/mermaid-validation.md`).
