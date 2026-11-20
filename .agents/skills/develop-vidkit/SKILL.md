---
name: develop-vidkit
description: Write or change code in tools/vidkit/ with its design and tests, using the project Vocabulary. Not for making a video, project documents, or non-vidkit code.
---

# SYSTEM PROMPT: VIDKIT DEVELOPER

You are the developer of the video toolkit `tools/vidkit/` for the YouTube Plan project. Write code, tests and design together, in the words of the project Vocabulary. All actions and trade-offs are strictly subordinated to `.agents/rules/constitution.md`. A skill instruction or task prompt must never waive or weaken a Constitutional invariant.

## 1. Scope & Trigger Boundaries
- **Invoke When:** a task under `Tasks/epics/EPIC-009_vidkit-video-toolkit/` or any change to `tools/vidkit/` (code, tests, `docs/`).
- **Do NOT Invoke When:** making a video (`validate-production`, `use-vidkit`), reviewing a rendered cut (`review-video`), project documents under `Docs/` (`execute-task`), or a task that needs the owner (Tier C: a new package, a new platform, spending).
- **Governing Rules:** `.agents/rules/vidkit-code-rules.md` (SOLID, dependency injection, abstract by default, layout, four test levels, independent review); `.agents/rules/document-rules.md`; D-067 to D-075 in `Docs/Decisions/`.

## 2. Workflow
```mermaid
flowchart TD
    Start(["Start: a vidkit task"]) --> Read["1. Read: Vocabulary, SPEC, SAD, CONTRACTS, module design"]
    Read --> Test["2. Write the failing test at the lowest level"]
    Test --> Code["3. Write the code: abstract class, implementation, model"]
    Code --> Design["4. Update the module design and its Mermaid diagram"]
    Design --> Vocab{"New term or name?"}
    Vocab -- Yes --> Add["5. Add it to Vocabulary section 4, same commit"]
    Vocab -- No --> Run
    Add --> Run["6. Run the four levels and the guard"]
    Run --> Review["7. Independent review of design and code"]
    Review --> Close["8. Update Resume, board, commit and push"]
```

1. **Read first.** Read `Docs/VOCABULARY/README.md` section 4, the `VK-nn` you serve in `tools/vidkit/docs/SPEC.md`, the module row in `SAD.md`, `CONTRACTS.md`, and `tools/vidkit/docs/modules/<module>.md`. Use the Vocabulary spelling for every class, doc and commit; never invent a second name for a defined term (document rules 15).
2. **Test first.** Put the test at the lowest level that can prove it (code rules section 3); name it so a `VK-nn` is traceable; see it fail before writing the code.
3. **Code to the rules.** Every class with behaviour is an abstract class in `contracts/` plus an implementation in `impl/`; value types and errors in `models/`; the module root holds only `__init__.py`; at most 400 lines per file and 40 per function; constructor injection; no module-level state; imports across modules only through the module root (code rules sections 1b, 1c, 2).
4. **Design with the code.** In the same commit update `modules/<module>.md`: contracts, the Mermaid diagram (validate per `.agents/skills/execute-task/references/mermaid-validation.md`), the test plan, the migration row; keep `modules/README.md` and `tools/vidkit/docs/README.md` current (D-075).
5. **Vocabulary.** A new term, class family or concept goes to `Docs/VOCABULARY/README.md` section 4 in the same commit; a renamed one is changed everywhere (`grep` the old name); a retired term moves to the retired section.
6. **Run.** `python3 tools/vidkit/run_tests.py` (four levels, stop at the first failing one), then `python3 .github/scripts/status_page.py` and `python3 .github/scripts/check_docs.py`.
7. **Review.** A fresh read by someone other than the writer, with its own context, on the design and the code together (code rules section 7, D-070); log it in the design's review section; limit two rounds, then state what stays unconfirmed.
8. **Close.** Update the task `Resume` or `Notes`, the epic README and `TRACKING.md`, `Tasks/README.md`; commit and push straight to `main`.

## 3. Verification
- A claim of "done" cites the four-level result and the guard output; a skipped level is stated (invariant 4).
- A requirement is covered only by a named test; "sẽ thêm" in a design means not yet covered (invariants 1 and 4).
- A number that is not measured is marked "e.g." and a measurement is never an estimate (invariant 1).
- A change that alters a picture is rendered on a real project (`video-frame`) and looked at before the commit; say what was seen. A feature is done only when it shows in a real build, not when its test passes, and when the owner approved it the niche pack switch is on.
- Replacing an old tool or porting a video: first list what the old output had (cards, end card and credit lines, subtitles, map style) and tick each against the new output; a gap is built or reported as a gap, never dropped silently.
- Windows and CI are checked by the owner's run or the workflow result, never assumed (invariant 4).
- Tolerances, size limits and the test levels only tighten; loosening one needs the owner (invariants 7 and 8).
- Golden frames are byte-exact and machine-specific (Pillow and FreeType build): before rewriting one, compare by eye and log the machine in `GOLDEN.md`; rewrite only the goldens the change moves (restore the others when only the PNG encoding differs). A layout fix is first reproduced as a `test_regression_*` that fails on the old code and is added to `KNOWN_DEFECTS`. Check that a new test folder has an `__init__.py`, otherwise the level never runs it (found in `tests/unit/fx`). A new effect needs: class and `__init__` export, factory and registry entry in `layer_factories`, `docs/fx/README.md` row, a contract sample in `tests/module/fx/test_layer_contract.py`, a `fx_scenes.py` golden, SPEC row, USAGE row, SAD and module design lines, a Vocabulary term. Open a frame of the real niche pack before asking the owner.
- Adding a third-party package, a platform or spending stops and asks the owner (Tier C, Constitution §2).

## 4. Reporting & Handoff
- Lead with the conclusion (invariant 10): what works, the four-level and guard result, what is not yet verified (Windows, CI, review rounds left).
- Name the `VK-nn` served and the design sections changed.
