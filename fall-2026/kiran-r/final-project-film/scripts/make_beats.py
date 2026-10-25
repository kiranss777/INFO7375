"""Writes beat_sheet.json from the narration below (one picture, one idea per beat)."""
import json, pathlib

BEATS = [
 ("B00", "what it is", "B00_SilosToLayer",
  "This is a pitch for my final project. Nothing is built yet. Companies keep their data in silos: different databases with different schemas, and policies and governance rules in PDFs, Word files and wikis. None of it talks to each other, so people stitch it together by hand. I will build a conversational layer on top: agents you ask in plain English, that pull from every silo and answer with their sources.",
  "Separate silos (databases, policy files) at the bottom; a single conversational layer slides in on top."),
 ("B01", "the MCP part", "B01_McpPlugs",
  "And it will be an MCP server. That means you plug it into Claude, Cursor, or any app that speaks the Model Context Protocol, and use it downstream, instead of opening one more dashboard.",
  "One MCP server box in the middle, plugged into Claude, Cursor, and your own app."),
 ("B02", "why care: the problem", "B02_CrossSiloQuestion",
  "Most real questions cross silos. A number from one database, related records in another database with a different schema, and a rule from a policy file. Today someone writes a query for each system, matches the same entity across schemas by hand, then reads the policy to see what applies.",
  "One question fans out to two databases and a policy file; the key mismatch between schemas is marked."),
 ("B03", "why care: alternatives", "B03_Alternatives",
  "I looked at real alternatives. Snowflake Cortex Agents already combines SQL and document search, but your data has to live in Snowflake. Vanna is open source text to SQL, for databases only. And the MCP database servers I found connect one database at a time. What I'll add: one MCP server across several silos with different schemas, where every answer cites where it came from.",
  "Three existing options vs the planned layer."),
 ("B04", "what makes it special", "B04_CheckerGate",
  "A fluent wrong answer is worse than no answer. So every answer will be checked before it's returned. The query is rerun and must return the same rows. Every quote must appear word for word in its document. If nothing supports an answer, it says so.",
  "Draft answer passes a checker gate: shown or rejected."),
 ("B05", "the artifact", "B05_RepoContents",
  "When it's done, it will be a public GitHub repository. The MCP server. A synthetic company to run it on: two databases with different schemas, and about twenty policy documents in PDF, Word and Markdown. An answer key of about sixty questions I write by hand. And an evaluation log with a failure analysis.",
  "Planned repository tree."),
 ("B06", "who opens it", "B06_FirstSixtySeconds",
  "The target role is AI engineer. The reader is a hiring manager or an engineer on an applied AI team. In the first sixty seconds they'll see a short recording of the server plugged into Claude, answering a cross-silo question with sources. Then the scoreboard. Then one command to run it on the bundled data.",
  "Sixty-second timeline with three stops."),
 ("B07", "what it proves", "B07_SkillsMap",
  "It will show five skills from this course. Prompt contracts, for the answer format. Verification, through the checker. An agent loop that routes across silos and retries on errors. Evaluation, against the answer key. And source grounding. It won't prove that it works on real enterprise data, or that it enforces real access control.",
  "Five course skills around the server; one boundary line."),
 ("B08", "in, out, first", "B08_InOutFirst",
  "Scope. In: read only questions over two databases and one folder of documents. Out: no real company systems, no writes, and no real permission enforcement. Governance documents are read, not enforced. First: an MCP server over one database, connected to Claude, answering twenty table questions. You'll know it ran when the eval script prints a score and the log gets a dated row.",
  "IN / OUT / FIRST boxes."),
 ("B09", "what could sink it", "B09_RiskJoin",
  "The real risk is the join across silos. The same entity is often keyed and formatted differently in each system, so a join can run fine and quietly match the wrong records. So I'll keep a hand-written key mapping with tests, add questions designed to trip it, and report wrong but confident as its own number. And I'll write every expected answer before the system runs.",
  "Two schemas with mismatched IDs, a wrong join, and the mitigations."),
 ("B10", "why this project", "B10_HaveVsNew",
  "Why this project? It's a mix, mostly learning. What I already have: checking AI output against a source. In my previous assignment I wrote a script that compared AI-tailored résumés to the original, and it found added skills in twelve of thirteen. What's new to me: building MCP servers, text to SQL across schemas, and document retrieval.",
  "Have vs new, with ASGN3 evidence tag."),
 ("B11", "exists vs will exist", "B11_ExistsVsWill",
  "Where it stands: today, this brief and this film exist. Everything else is will.",
  "Exists today vs will exist."),
]

beats = []
for bid, act, scene, text, intent in BEATS:
    beats.append({
        "beat_id": bid, "act": act, "narration_text": text,
        "visual_intent": intent,
        "voice": "am_onyx", "engine": "kokoro",
        "estimated_duration_s": round(len(text.split()) / 2.5, 1),
        "shot": {"type": "GRAPHIC", "source": "own", "lane": "manim"},
        "graphic": {"engine": "manim", "manim": scene},
    })

sheet = {
    "metadata": {
        "title": "Final Project Pitch - Conversational Layer over Enterprise Data",
        "slug": "final-project-film",
        "topic": "FINAL PROJECT PITCH",
        "register": "plain",
        "engine": "kokoro",
        "voice_kokoro": "am_onyx",
        "aspect": "16:9",
        "clock": "narration",
        "note": "Student pitch film for INFO7375. Pitch only: nothing in the project exists yet. All drawings are constructed (labelled on screen). Narration is the student's own script read by a local Kokoro stock voice.",
    },
    "beats": beats,
}
out = pathlib.Path(__file__).resolve().parents[1] / "beat_sheet.json"
out.write_text(json.dumps(sheet, indent=1, ensure_ascii=False), encoding="utf-8")
print(out, sum(len(b[3].split()) for b in BEATS), "words")
