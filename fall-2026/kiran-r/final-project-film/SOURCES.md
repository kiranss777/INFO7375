# SOURCES

## What I used
| Item | What for | Licence / terms |
|---|---|---|
| Brutalist toolkit, `github.com/nikbearbrown/brutalist.art` at `29ba0e8` | Audio-first pipeline, QC gates, compile | Course toolkit; used locally, free pipeline only |
| Kokoro TTS (`kokoro-onnx`, voice `am_onyx`) | Narration | Bundled with the toolkit; runs locally |
| Manim Community 0.18.1 | Drawing all 12 pictures | MIT |
| ffmpeg 9.0.1 | Assembly | LGPL/GPL build from gyan.dev |
| Georgia, Arial | On-screen type | Ship with Windows; not redistributed |

## Alternatives named in the film (read 2026-10-25)
- Vanna, `https://github.com/vanna-ai/vanna`: open-source (MIT) text-to-SQL. A third-party listing says the repo may have been archived in March 2026; I did not confirm that.
- MCP database servers: the Postgres and SQLite reference servers from `https://github.com/modelcontextprotocol/servers` (each connects to one database).
- Snowflake Cortex Agents, `https://docs.snowflake.com/user-guide/snowflake-cortex/cortex-agents`: orchestrates Cortex Analyst (structured, text-to-SQL) and Cortex Search (unstructured) inside Snowflake.

## What I made
- The project idea, and the decision to narrow it.
- PROJECT-BRIEF.md, the narration and the beat sheet (reviewed and edited by me).
- All pictures are constructed sketches drawn in code (`scenes.py`). None is a screenshot of a working system, because none exists.

## What Claude contributed (Claude Code, Opus 5.5, 2026-10-25)
- Drafted the narrowed project framing, PROJECT-BRIEF.md, the narration, `scenes.py`, `scripts/make_beats.py` and these docs from my idea.
- Ran the web searches that found the two alternatives, and flagged that Cortex Agents already combines both data types.
- Ran the Brutalist pipeline and gates, and fixed the Windows-specific failures logged in FRICTIONAL.md.
- No Claude response is shown in the film.

## Real data shown
- B10 quotes one number from my own ASGN3 evidence (2026-10-08): added skills found in 12 of 13 tailored résumés. No résumé text, names or employers are shown.

## Third-party assets
None. No stock footage, images, music or icons.
