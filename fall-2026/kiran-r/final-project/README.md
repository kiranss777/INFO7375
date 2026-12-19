# Final project: LaborLens

- **Name:** Kiran Rao
- **Project:** LaborLens, a multi-agent assistant that answers "How will AI affect this job, in this region?" from
  governed BLS, O*NET and AI-exposure data, with every number checked in code. It applies the pitched cross-source MCP
  design to real public labor-market data; FRICTIONAL.md logs the change and the reasons.
- **Repository:** https://github.com/kiranss777/laborlens (private; GitHub user nikbearbrown is a collaborator)
- **Pull request:** https://github.com/kiranss777/laborlens/pull/16 (branch `contrib/kiran-r-validation`)
- **Final commit:** `09e204e5da9a44665155f7628e358cc1892937ae`
- **Portfolio piece:** https://kiranss777.github.io/laborlens-case-study/ (PDF: https://kiranss777.github.io/laborlens-case-study/laborlens-case-study.pdf; the same text is `docs/case-study.md` in the repository)
- **Video:** https://youtu.be/YXutA8FdyYc

**Note: the live site answers only while two Databricks Apps are running.** On Databricks Free Edition they stop and the automatic restart doesn't work, so I start them by hand, about once a day. The tests, checks and recorded evidence in the repository don't need them. Details: the note at the top of the repository's README.

## Where the evidence is

| Requirement | In the repository |
|---|---|
| Why believe it: what it is, how to run, how validated, why the decisions | `README.md` |
| Process log, and responses to the self-audit | `FRICTIONAL.md`, `FRICTIONAL-RESPONSES.md` |
| Run log, and the audit and test outputs the gates produce | `RUN_LOG.md`, `reports/` |
| Two-customer pair | `AGENTS.md`, `docs/laborlens.card.md` |
| Verified-data attestation | `docs/attestation.md` |
| Honest run, break attempt, metric readout | `docs/honest-run.md`, `scripts/break_attempts.py`, `scripts/plausibility_audit.py`, `reports/baseline-2026-12-10/` |
