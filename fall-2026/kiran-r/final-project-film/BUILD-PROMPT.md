# BUILD-PROMPT — how to rebuild this film

## Prompts (Claude Code, 2026-10-25)
1. Pasted the assignment text, then: "this is the assignment".
2. "we have brutalist already setup right?"
3. "my project at a high-level: Companies have a lot of data, structured & unstructured data, and i will build a system that let's u talk to it"

From these, Claude Code narrowed the idea, wrote PROJECT-BRIEF.md and the narration (in `scripts/make_beats.py`), drew `scenes.py`, and ran the pipeline below.

## Commands (Git Bash on Windows, run from the Brutalist checkout)
```bash
# 0. assumes ../final-project-film sits next to the brutalist.art checkout
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8      # Windows: the pipeline otherwise reads UTF-8 files as cp1252

# 1. beat sheet from the narration
python ../final-project-film/scripts/make_beats.py

# 2. audio is the clock (local Kokoro, $0)
python runtime/scripts/generate_audio_kokoro.py ../final-project-film

# 3. gates L/A/W/B + render every Manim scene + review cut + gate V
bash ./art run ../final-project-film

# 4. clean master
bash ./art final ../final-project-film --height 1080
```
