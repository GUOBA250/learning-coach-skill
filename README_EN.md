<div align="center">
  <h1>learning-coach-skill</h1>
  <p><a href="README.md">中文</a></p>
  <p><em>A technical interview coach for planning, fundamentals, algorithms, project walkthroughs, mock interviews, and review.</em></p>
  <p>
    <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-yellow.svg"></a>
    <a href="https://www.npmjs.com/package/learning-coach-skill"><img alt="npm version" src="https://img.shields.io/npm/v/learning-coach-skill"></a>
    <img alt="Type: Agent Skill" src="https://img.shields.io/badge/Type-Agent%20Skill-7c3aed">
    <img alt="Codex" src="https://img.shields.io/badge/Codex-Agent%20Skill-0A66C2">
  </p>
</div>

An AI study coach that resumes from local learning records. Share your interview target, available time, and starting point to get a plan in stages. Fundamentals, algorithms, and projects each use evidence from your answers or practical work, so the next session can pick up where you stopped.

The coach helps you understand the material and eventually solve problems without AI. Plans organize study time, practice reveals gaps, independent assessment checks what you can do, and the ledger carries the evidence into the next session.

## Seven study modes

| Mode | Try saying | What it does |
| --- | --- | --- |
| 📅 Planning | `My interview is in 14 days. I can study two hours a day.` | Checks progress and due reviews, then lays out milestones and study blocks with concrete outcomes |
| 📚 Interview fundamentals | `Explain how browser caching works.` | Starts with a concrete problem, follows one example through the mechanism, then gives an interview-ready explanation. An in-session assessment comes separately and uses your own answer |
| 🧮 Algorithms | `Start with the problems due for closed-book practice.` | Uses the algorithm ledger to queue practice. New lessons can trace the reasoning, the code, and state changes. A problem leaves the queue after correct, confirmed independent closed-book work and any review interval required by the workspace |
| 📂 Project walkthroughs | `Trace this button click from the page to the database.` | Connects the business action to the code, data flow, and evidence. Interview explanations and hands-on work each have their own goals |
| 🎤 Mock interviews | `Run a first-round backend interview, one question at a time.` | Asks one question at a time. Full simulations hold feedback until the end. Coaching simulations give feedback after each question |
| 🔁 Review | `Quiz me on the fundamentals due today.` | Picks due items from the ledger and records independent retests separately from coached corrections |
| 🚀 Getting started | `I want to study, but I haven't managed to start.` | Offers one small action you can do immediately, then helps you move into the session |

You can also ask for a progress report, a teaching demonstration, or to wrap up. A progress report reads existing records. A demonstration gives a sample and leaves answers, scores, and retests for a formal session. Wrapping up saves what you finished and where to resume.

## Five ways to work through a topic

| Intent | Example |
| --- | --- |
| Deep lesson | “Use one tree to derive the diameter algorithm and explain what each call returns.” |
| Focused question | “Why does this line add one?” |
| Step-by-step lesson | “Explain one step at a time and wait for me to continue.” |
| Independent assessment | “Use my ledger to test me closed-book. Give me just the question.” |
| Quick review | “Give me the core idea and common pitfalls.” |

State tables and diagrams make timing and data changes visible in chat. When the same misconception keeps recurring, the coach pauses questions and rebuilds the mental model before resuming practice. You can explicitly request a standalone HTML demo. Algorithm lessons connect shared patterns to relevant problems verified in the ledger. [Teaching examples](skill/learning-coach/references/examples/教学示例.md)

## Quick start

Installation requires Node.js 16 or later. The Skill itself is Markdown, and your client handles file access during study.

```bash
npx learning-coach-skill install
```

Open a new conversation in Codex, type `$` to select `learning-coach`, then tell it what you want to do.

```text
$learning-coach My interview is in 14 days and I can study two hours a day. Plan around my current progress.
$learning-coach Show me how you would teach Vue reactivity.
$learning-coach Quiz me on the fundamentals due today, one at a time.
$learning-coach Let's stop here. Save where I should resume.
```

The default destination is `~/.agents/skills/learning-coach-skill/`. Use the same install target when upgrading. The installer preserves customized profiles. If you installed with `--codex`, use that flag again for updates. `doctor` reports the destination and installation status.

```bash
npx learning-coach-skill doctor
```

## Use with Learning Coach Bridge

Learning Coach Skill works on its own for planning, question selection, closed-book assessment, and local review records. Add Bridge when you want to learn directly in native ChatGPT. The Skill hands off the current item and the necessary context. Bridge preserves teaching checkpoints and returns a structured outcome to Codex.

1. Install the Skill in your study workspace and keep your existing three ledgers.
2. Follow the Bridge guide to clone the repository, bind an existing native ChatGPT conversation, and add the handoff instructions to your workspace configuration.
3. Choose a study item in Codex and move to ChatGPT for a deep lesson. Send **教学结束** (“End the lesson”) in ChatGPT, then **继续学习** (“Continue studying”) in Codex. Codex validates the outcome and schedules an independent retest. Save a checkpoint before pausing or switching conversations.

Progress still comes from your existing ledgers. Bridge stores its local conversation bindings and checkpoints for resumption. [Bridge setup and workflow](https://github.com/GUOBA250/learning-coach-bridge/blob/main/README_EN.md#setup)

## Design principles

- **Teach first, assess separately.** You can enable an interview-question preview in your profile. A new fundamentals or project lesson opens with a sourced question and immediately explains the topic. The formal question comes later.
- **State the assumptions.** An oral assessment presents one question at a time with the conditions that affect the answer. If a missing premise affected the result, the coach withdraws the score and keeps the answer and correction in the record.
- **Identify the gap before choosing a focused correction or a fresh explanation.** A first attempt, a coached retry, and an independent retest each have their own record. Closed-book algorithm practice follows your workspace's review schedule. Work done after reading a solution is recorded separately.
- **Connect project claims to evidence.** Start with a page action or requirement, then check the code, logs, or actual behavior. Describe your part and any AI assistance accurately when discussing your contribution.
- **Resume from the ledger.** Read current progress before assigning review or new material. Update the ledger before writing a checkpoint. Near a hard stop, leave the unfinished step for next time.

## A typical day

1. **Get started.** Share today's study window and hard stop, then check your previous checkpoint and due reviews.
2. **Review.** Answer one due fundamentals question or rewrite one algorithm from memory. Check your answer and record the step to revisit.
3. **Learn or practice.** Work through one complete topic or trace and verify a real project action. Use a separate question for any scheduled oral assessment.
4. **Wrap up.** Save your actual attempts, corrections, and next step. Resume from the ledger next time.

## Local records and personalization

- **Profile.** Use the [profile template](skill/learning-coach/profiles/TEMPLATE.md) to set your goals, material, study windows, and teaching preferences.
- **Progress.** Separate ledgers track fundamentals, algorithms, and projects. A checkpoint tells you where to resume. The public package provides rules and templates, and your study records live in your own workspace.
- **Checks.** The source repository includes a read-only checker for review dates, inventories, and queues. It also lists algorithm problems you have studied that still await assessment. The checker requires Python 3. [Progress and environment reference](skill/learning-coach/references/rules/进度与环境规范.md)

```bash
python3 skill/learning-coach/scripts/check_progress.py --workspace /path/to/workspace --date YYYY-MM-DD
```

## Repository layout

```text
learning-coach-skill/
├── skill/learning-coach/
│   ├── SKILL.md          # Entry point and mode selection
│   ├── profiles/         # User profile template
│   ├── references/       # Mode-specific rules, templates, and examples
│   └── scripts/          # Local ledger checker
├── bin/                   # npm installer
├── scripts/               # Link, installer, and progress checker tests
└── CHANGELOG.md
```

## FAQ

**What if the Skill doesn't appear?** Start a new conversation and restart the client if needed. Use `npx learning-coach-skill doctor` to check the default install target. If you used `--codex` when installing, pass it to `doctor` as well.

**How do I continue in another workspace?** Put your existing profile and records in the workspace you want to use and ask the coach to resume there. It checks the records and pending items before planning your next block.

**What if I only want to see how it teaches?** Ask for a demonstration. You can see sample questions and answers, and you can start a formal exercise separately when you're ready.

## Recent update

**v0.12.0** distinguishes deep lessons, focused questions, step-by-step teaching, independent assessment, and quick review. It traces state changes with concrete examples and pauses questions to reteach recurring misconceptions. Study records follow the existing ledger rules.

**v0.11.0** plans reviews around available capacity, reserves time for independent recall before introducing new material, and rotates review topics. It separates applied exercises from the main interview question and reports overdue, due today, and future reviews separately. See [CHANGELOG.md](./CHANGELOG.md).

## Maintenance and license

Shared rules live under `skill/learning-coach/`. Keep personal goals, preferences, and learning records in your own workspace. Run `npm test` to check Markdown links, the installer, and the local progress checker.

MIT. See [LICENSE](LICENSE) for the full terms.
