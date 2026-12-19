# Final project: LaborLens

- **Name:** Kiran Rao
- **Project:** LaborLens, a multi-agent assistant that answers "How will AI affect this job, in this region?" from
  governed BLS, O*NET and AI-exposure data, with every number checked in code. It applies the pitched cross-source MCP
  design to real public labor-market data; FRICTIONAL.md logs the change and the reasons.
- **Repository:** https://github.com/kiranss777/laborlens (private; GitHub user nikbearbrown is a collaborator)
- **Pull request:** https://github.com/kiranss777/laborlens/pull/16 (branch `contrib/kiran-r-validation`)
- **Final commit:** `23296f96980f8a1e94456b84f4a1ae5ba3a12fae`
- **Portfolio piece:** https://kiranss777.github.io/laborlens-case-study/ (PDF: https://kiranss777.github.io/laborlens-case-study/laborlens-case-study.pdf; the same text is `docs/case-study.md` in the repository)
- **Video:** https://youtu.be/YXutA8FdyYc

**Note: the live site answers only while two Databricks Apps are running.** On Databricks Free Edition they stop and the automatic restart doesn't work, so I start them by hand, about once a day. The tests, checks and recorded evidence in the repository don't need them. Details: the note at the top of the repository's README.

## What's next

The roadmap (`docs/roadmap.md`) plans the next three questions LaborLens should answer, building on the research group's work:

1. **What it takes to start a job:** BLS entry requirements (experience and training). A bug that hid them is fixed on a branch, not yet loaded.
2. **Which tasks AI touches, and whether it automates or assists them:** task-level evidence using the phase tags from *A New Shape for Work* and the Anthropic Economic Index, giving a cited "how this job might change" pattern that shows the task evidence for *The Junior's Curve* idea one occupation at a time, never a forecast.
3. **How exposed each industry is:** BLS OEWS industry estimates, the measure *Treating AI as a Macro Shock* plans.

It also watches *The Shape of the First Rung* for its entry-level indicator.

## Where the evidence is

| Requirement | In the repository |
|---|---|
| Why believe it: what it is, how to run, how validated, why the decisions | `README.md` |
| Process log, and responses to the self-audit | `FRICTIONAL.md`, `FRICTIONAL-RESPONSES.md` |
| Run log, and the audit and test outputs the gates produce | `RUN_LOG.md`, `reports/` |
| Two-customer pair | `AGENTS.md`, `docs/laborlens.card.md` |
| Verified-data attestation | `docs/attestation.md` |
| Honest run, break attempt, metric readout | `docs/honest-run.md`, `scripts/break_attempts.py`, `scripts/plausibility_audit.py`, `reports/baseline-2026-12-10/` |
| Roadmap | `docs/roadmap.md` |
