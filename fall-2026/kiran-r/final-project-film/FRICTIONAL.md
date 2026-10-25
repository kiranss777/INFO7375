# FRICTIONAL — dated log

### 2026-10-25 — timing
The Canvas due date was 2026-10-24 23:59. This film was built on 2026-10-25.

### 2026-10-25 — choosing and narrowing the project
- My idea: a system that lets you "talk to" a company's structured and unstructured data.
- Friction: as stated, that is the assignment's own "wrong size" example (an AI app with no named reader).
- Narrowed it to: one question that can need both a database and documents; every answer shows its receipts (SQL plus rows, quoted passage) or refuses; scored against a public answer key; synthetic data only.
- While checking alternatives I found that Snowflake Cortex Agents already combines text-to-SQL and document search. So "nobody does both" would have been false. I dropped any novelty claim and pitched checkability instead.
- Claude Code first proposed a different project (a claim checker for AI-tailored résumés, building on ASGN3) before I gave my own idea. Not used.

### 2026-10-25 — Brutalist setup
- My checkout was already installed from earlier work (Kokoro model, Remotion node modules, ffmpeg, Manim 0.18.1). `git fetch` showed it was level with upstream (`29ba0e8`).
- The checkout already carried two local Windows fixes made earlier: ffmpeg font-path escaping in `compile.py`, and `npx` lookup via `shutil.which` in `remotion_scenes.py`.
- There is **no `show-tell` skill** in this checkout. I followed its intent by hand: one simple drawn Manim picture per beat, little on-screen text, with the narration carrying the explanation.

### 2026-10-25 — gate friction
- `static_scene_check.py` crashed before checking anything: `UnicodeEncodeError` printing `✗` to the Windows cp1252 console. Fixed by running with `PYTHONIOENCODING=utf-8`.
- Run directly, `static_scene_check.py` looks for a class `BearsDoodlesVideo`; it needs `--class <Scene>`, as `run.sh` passes it.
- Gate A's geometry stub has no `normalize()`, so scene B06 failed with `NameError`. I rewrote its connector lines with `Line(..., buff=0.9)`.
- Gate F refused to render until `FACTCHECK.md`, `SHOTLIST.md` and `PROMPTS.md` existed. Writing FACTCHECK.md doubled as my honesty-rule check.
- Gate A reported warnings (not errors) on B04 and B08; the pipeline continues on warnings.

### 2026-10-25 — narration
The narration is my script, in the first person, read by Kokoro's stock voice `am_onyx` (local, free). It is not a recording of my own voice.

### 2026-10-25 — render attempts
- **Run 1 failed:** `UnicodeDecodeError` in `run.sh`'s inline Python. It opens `beat_sheet.json` with Windows' default cp1252, and my narration has UTF-8 characters (é in "résumés", curly quotes). Fix: run with `PYTHONUTF8=1`.
- **Run 2 compiled only empty slates:** `run.sh` finds scenes with the regex `class B.._\w+\(Scene\)`, and my scenes inherited from a shared `Beat` base class, so none matched. I stopped the run and rewrote every scene to subclass `Scene` directly, with helper functions instead of inheritance.
- **My own visual check before the 4K render** (a low-res last-frame contact sheet) caught four defects the static gates passed:
  - the ✓ glyph rendered as a missing-character box in Arial, so I used "yes"/"no",
  - B00's refusal line overlapped the answer card,
  - B01's red caption collided with the table and document labels,
  - B04's descriptions ran outside their box.
  All fixed and re-previewed before run 3.
- **Run 3 stopped at Gate A:** the gate runs a copy of `scenes.py` from a temp folder, where my code couldn't find `beat_sheet.json` (I read narration durations from it). Fixed with a fallback: no sheet means no hold padding.
- **Run 4 stopped at Gate B (strict):** the shared title and corner tag sat a fraction outside the safe area on B00. I moved both inward in the shared helper.
- **Run 5 stopped at Gate B on B01.** Instead of finding errors one 4K render at a time, I ran Gate B's audit (dry run) on all 11 scenes. Fixed in one pass:
  - B01's question text was wider than its box,
  - the corner tag collided with card bottoms and captions,
  - B02's footnote sat outside the safe area,
  - B05's number labels sat on top of their circles (labels-on-curves rule).
  After that, all 11 scenes audited clean.

### 2026-10-25 — rewrite after watching the first cut
- The first cut, generated from my one-line description, pitched a narrower project titled "Receipts", built around a refunds example. That wasn't what I meant. Claude Code had picked the title and the example without asking me.
- I restated the project: a unified conversational layer over siloed enterprise data (databases with different schemas, policy and governance documents in different formats), with agents you talk to in plain English, shipped as an MCP server you can plug into Claude, Cursor or downstream apps. No name. Generic, not tied to any single use case.
- I switched the narration to a male voice (Kokoro `am_onyx`).
- Rewrote the narration (12 beats, about 3:20) and all scenes. Ran every gate on every scene (A, W, B) plus a low-res visual check before rendering: all clean on the first pass this time, because of the earlier fixes.
