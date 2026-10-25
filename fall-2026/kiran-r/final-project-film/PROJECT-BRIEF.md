# PROJECT-BRIEF — a conversational layer over enterprise data, shipped as an MCP server

**Stack (planned):** Python, the MCP Python SDK, SQLite, the Claude API, document parsing for PDF/DOCX/Markdown, keyword retrieval, pytest. All data synthetic.

## 1. What is it?

It will be a conversational layer on top of siloed enterprise data. You ask a question in plain English; agents pull from several databases with different schemas and from policy and governance documents in different file formats, and answer with their sources. It will be packaged as an MCP server, so it plugs into Claude, Cursor or any MCP-capable app and can be used downstream.

When it is done, it will be a public GitHub repository with:
- the MCP server,
- a synthetic company to run it on: two databases with different schemas, plus about 20 policy documents in PDF, Word and Markdown,
- an answer key of about 60 questions whose answers I work out by hand before the system sees them,
- an evaluation log and a failure analysis.

## 2. Why would anyone care?

Company data sits in silos that don't talk to each other. Most real questions cross them: a number from one database, related records in another database with a different schema, and a rule from a policy file. Today someone writes a query per system, matches the same entity across schemas by hand, and reads the policy to see what applies.

Alternatives I looked at (2026-10-25):
- **Snowflake Cortex Agents** already combines text-to-SQL and document search in one agent, but the data has to live in Snowflake.
- **Vanna** is open-source text-to-SQL, for databases only.
- **MCP database servers** (for example the Postgres and SQLite reference servers) connect one database at a time.

What mine will add: one MCP server across several silos with different schemas, where every answer cites where it came from and is checked by code before it's returned. Combining data sources is not new; the difference is a cross-silo layer that plugs into any MCP client and can be checked.

## 3. Who opens it, and what do they do?

- **Target role:** AI Engineer / Applied AI Engineer.
- **Reader:** a hiring manager or engineer on an applied-AI team.
- **First sixty seconds:**
  1. a short recording of the server plugged into Claude, answering a cross-silo question with sources,
  2. the evaluation scoreboard (right, wrong, correctly refused, wrong-but-confident),
  3. one command that runs it on the bundled synthetic data.

## 4. What does it prove about me?

| Course skill | Where it will show |
|---|---|
| Prompt contracts | The answer format is a contract: answer, queries, rows, quotes, or an explicit refusal. Output that breaks the contract is rejected, not shown. |
| Verification | A checker re-runs every query and string-matches every quote before an answer is returned. |
| Agent loops | Routing across silos; retry on query errors, up to a fixed limit. |
| Evaluation | A hand-built answer key, scored on every change, logged in `EVAL-LOG.md`. |
| Source grounding | No answer without a cited row or passage. |

A reviewer could fairly conclude that I can build an MCP-based agent system whose output is checked by code rather than trusted. They could not conclude that it works on real enterprise data or enforces real access control.

## 5. What is in, what is out, what comes first?

- **In:** read-only questions over two databases and one folder of documents.
- **Out:** it will deliberately **not** connect to real company systems, write to any database, or enforce real permissions. Governance documents are read, not enforced.
- **First:** an MCP server over one database, connected to Claude, answering 20 table-only questions from the answer key. **How you'd know it ran:** `python eval.py` prints a score, and `EVAL-LOG.md` gets a dated row.

## 6. What could sink it?

**A quiet wrong join across silos.** The same entity is often keyed and formatted differently in each system (`id = 123` vs `ref = REF-00123`). A join can run without error and match the wrong records. What I will do:
- keep a hand-written key mapping, with tests,
- add answer-key questions designed to trip it,
- report "wrong but confident" as its own number.

Second risk: I write the answer key myself, so I will write every expected answer, as hand-run queries, before the system runs. Synthetic data is cleaner than real data, which is a limitation I will state, not fix.

## 7. Why this project?

It is a mix, mostly learning.

- **Already have, with evidence:** checking AI output against a source. In ASGN3 (October 2026) I built a Claude Code résumé-tailoring skill and a checker script (`check_tailored.py`) that compared each tailored résumé to the base one. It found added skills in 12 of the 13 résumés I checked.
- **New to me:** building MCP servers, text-to-SQL across different schemas, and retrieval over documents in mixed formats.

---

### Exists today
- This brief, the beat sheet and the pitch film.
- Evidence of the existing skill: the ASGN3 tailor skill and `check_tailored.py` (October 2026, in my ASGN3 folder; personal data stays out of this repo).

### Will exist
- The MCP server and the answer checker.
- The synthetic company: two databases and a policy folder.
- The answer key (about 60 questions) and `eval.py`.
- `EVAL-LOG.md` and the failure analysis.
