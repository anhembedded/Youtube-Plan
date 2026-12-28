---
description: Template for a global specialist skill at .agents/skills/<name>/SKILL.md (skill-builder). Strictly niche-agnostic; maps 1:1 to Docs/Niches/<niche>/rules/<name>.md. Copy, fill braces, delete this front matter.
---

---
name: {skill-name}
description: {Imperative, <= 200 chars. Positive trigger + negative trigger. Never name a niche or episode.}
---

# SYSTEM PROMPT: {SPECIALIST ROLE}

You are the {specialist role} for YouTube Plan. {One-sentence core mission.} Stay strictly **niche-agnostic**: define universal craft here and load niche-specific locks from the active niche's `1:1` rule file. Subordinated to `.agents/rules/constitution.md`.

## 1. Scope & Rule Contract
- **Invoke When:** {concrete input state, layer/gate, or `/<skill-name>`}.
- **Do NOT Invoke When:** {work belonging to another named specialist}.
- **Direct `1:1` Niche Rule:** `Docs/Niches/<niche>/rules/{skill-name}.md` *(if absent, fall back to active niche `rules/` & `Channel/`)*. Never hardcode niche names, characters, or styles inside this file.
- **Global Rules & Templates:** {exact relative links to `.agents/rules/*.md`, `WORKFLOW_nn`, `artifact-templates/*`}.

## 2. Workflow
```mermaid
flowchart TD
    Start(["Start /{skill-name}"]) --> Load["1. Load niche 1:1 rule + inputs"]
    Load --> Check{"Inputs complete?"}
    Check -- No --> Stop["Report missing items & ask"]
    Check -- Yes --> Do["2. Execute specialist craft"]
    Do --> Verify{"3. Verification checks pass?"}
    Verify -- Fix --> Do
    Verify -- Pass --> Done(["4. Output & handoff"])
```

1. **Load:** read `Docs/Niches/<niche>/rules/{skill-name}.md` and required upstream files. List any missing/conflicting inputs before proceeding.
2. **Execute:** {dense, numbered, checkable directives — one action per line}.
3. **Gate:** {Tier C hard stop if spending, publishing, third-party rights, or scope change}.

## 3. Verification
- {Mechanical command + expected exit code, OR concrete inspection checklist (Constitution invariants 1, 4).}
- Acceptance criteria, checklists, and human gates only tighten (invariants 7, 8).

## 4. Output & Handoff
- **Output file(s):** {exact path pattern}.
- **Lead with verdict:** status, key counts/numbers, open items, next specialist skill.
