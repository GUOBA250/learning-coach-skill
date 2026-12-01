# Changelog

## 0.11.0 — 2026-12-01

- 按到期负担、实际用时和板块覆盖安排复习，开新前预留独立复测容量。
- 统一按时段切块、应用与主问题验收、补述和复测的记录规则。
- 进度核对区分逾期、今日、未来与待排；异常日期不隐藏其余有效记录。

## 0.10.1 — 2026-11-25

- Keep standalone learning demonstrations free of required responses, assessments, and retest entries.
- Put answer-changing assumptions in assessment questions. Clarify missing premises and withdraw affected scores while preserving the learner's answer and correction history.
- Add an optional profile preference to open new interview fundamentals and project lessons with a sample interview question followed immediately by teaching.
- Ship the existing local refinements to oral assessment, review scheduling, project lessons, and session stopping rules. Report algorithms awaiting assessment in the local ledger checker.

## 0.10.0 — 2026-11-12

- Replace conflicting legacy workflows with current mode routing and local-file continuity.
- Distinguish assessment, demonstration, status queries, rest, and skill maintenance.
- Keep original cold-test scores separate from coached retellings.
- Add a read-only Markdown ledger checker for stable IDs, dates, inventory deduplication, and algorithm queues.
- Install the explicit Codex target into ~/.codex/skills/learning-coach, preserve local profiles on upgrade, and avoid a redundant default target with --all.
- Remove the author’s private profile from the public package; retain a compatibility pointer and user template.
- Add installer and ledger regression tests.

The checker requires Python 3; the installer continues to require Node.js 16 or newer. Existing personal ledgers are not bundled or published. Legacy duplicate installations are not automatically deleted.
