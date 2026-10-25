# Final Project Pitch Film — Conversational Layer over Enterprise Data (MCP)

- **Name:** Kiran Rao
- **Working title:** Conversational Layer over Enterprise Data (MCP)
- **Project:** a conversational layer over siloed enterprise data (databases with different schemas, policy and governance files), shipped as an MCP server for Claude, Cursor and downstream apps. No name yet.
- **Target role:** AI Engineer / Applied AI Engineer
- **Runtime:** 3 min 19 s (199.3 s)
- **Film:** `final-project-film.mp4`
- **Status:** pitch only. Nothing in the project exists yet; every picture in the film is a labelled constructed sketch.

## What's here
| File | What |
|---|---|
| `final-project-film.mp4` | The rendered film (1080p) |
| `PROJECT-BRIEF.md` | The seven answers, plus exists-today / will-exist lists |
| `beat_sheet.json` | Narration and visual plan, with measured audio durations |
| `scenes.py` | The 12 Manim pictures, one per beat |
| `scripts/make_beats.py` | Narration source; writes `beat_sheet.json` |
| `BUILD-PROMPT.md` | Prompts and commands that rebuild the film |
| `SOURCES.md` | What I used, what I made, what Claude contributed |
| `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md` | Brutalist's required paperwork (Gate F) |
| `gates/` | Gate reports produced by the toolkit |
| `FRICTIONAL.md` | Dated log |

## Rebuild
You need the Brutalist toolkit (`git clone https://github.com/nikbearbrown/brutalist.art`, then `./setup --install`), with this folder next to the clone. From the clone, in Git Bash:

```bash
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
python ../final-project-film/scripts/make_beats.py
python runtime/scripts/generate_audio_kokoro.py ../final-project-film
bash ./art run ../final-project-film
bash ./art final ../final-project-film --height 1080
```

Everything runs locally and free: Kokoro narration, Manim drawings, ffmpeg assembly. No API keys, no uploads.
