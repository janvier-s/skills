---
name: workflow
description: Pick a named multi-step workflow for a task, such as fix-bug, task-to-change, improve-project or source-check, where each step uses its own agent pattern. Use for /workflow or when asked which workflow fits, to list workflows, or to run or launch a task with the appropriate workflow.
---

# Choose a workflow

A workflow is a named sequence of steps for a kind of job. Each step has its own pattern from the `pattern` skill, a check that ends it, and sometimes a gate where the user decides. `/pattern` picks one way of working; `/workflow` picks the whole route.

Resolve "that task" from the conversation, with its constraints and decisions. Resolve named projects through the local index and read their guidance. If there is no clear task, ask for it.

## What did the user ask for?

| Request | Action |
| --- | --- |
| Bare `/workflow` | Show the catalog names grouped by section, one line per section. Ask for the task. |
| `/workflow list` | Show each workflow's name and one-line use, grouped by section. |
| `/workflow [task]`, "which workflow?" | Recommend one workflow and show its plan (format below). Wait for a go-ahead. |
| `/workflow brief [task]` | One line naming the workflow and why, then the self-contained instructions. Leave them unsent. |
| `/workflow run [task]`, approval of a proposal | Carry out the workflow here, step by step. |
| `/workflow launch Opus [task]` | Choose the workflow and send it to the requested agent. Follow the `pattern` skill's launch rules. |

A named workflow (`/workflow fix-bug ...`) skips the choice. Read the whole request: "show me first" holds a run or launch; "plan only" limits it. Approval keeps the destination and scope that were proposed.

## Choose the workflow

Read [references/workflows.md](references/workflows.md). Match the outcome the user wants, not the words used: "the export is broken" wants `fix-bug`, unless they only want the cause (`diagnose`). Prefer the smallest workflow that reaches the outcome. If two fit, pick one and say in a line why not the other. If a task needs steps from a second workflow, keep the first as the base and name the borrowing, such as "task-to-change + visual check from ui-change". Compose a custom workflow only when no entry is a reasonable base. A task with a single obvious step needs no workflow: say so and point to `/pattern`.

If the task is clear but an input is missing or does not match what you find, still propose, list the assumption, and ask about it in the closing question.

## Fit the steps to the task

Start from the catalog steps, then adapt:

- Drop steps that do not apply and say so. Add a step only when the task needs it.
- Keep each step's default pattern unless the task changes its shape. Re-pick from the `pattern` skill's selection table: for example `parallelization` when a step splits into independent pieces, `react` when the next move depends on what is found.
- Make each check concrete for this task: a command, a count, a rendered page, a named file.
- Give every loop a try limit and a stop on success or no new evidence. Unless the catalog or user says otherwise: `react` up to 10 actions, fix loops up to 3 tries, visual loops up to 4 rounds.
- Keep the gates. Always gate commit (unless the user or project guidance allows it), merge, push, deploy, delete, publishing, sending and spending.
- Hand-offs between workflows are fine: a `diagnose` that ends in a fix continues with whichever workflow fits, such as `fix-bug` or `speed-up`.
- Use real capabilities. Write `cross-reflection` only when another agent or the user will review. In one chat, write `self-reflection`.

## Proposal format

```
Workflow: fix-bug (Bug to verified fix)
Why: one line. Not diagnose, because the user asked for a fix.

| # | Step | Pattern | Done when |
| 1 | Reproduce with a 3-row file | react, max 5 tries | last row missing in output |
| 2 | ... | ... | ... |

Gates: before commit.
Assumptions: only if any.
Trade-off: one line.
```

End with a short question: go, change a step, or pick another workflow.

## Run

Announce each step with its pattern in one line, do it, and show its check before moving on. After each step, check whether what you learned changes the next step's shape; if so, re-pick that step's pattern from the `pattern` skill (or drop/add a step) and note the change in one line before starting it. If a check fails past its limit, stop and report what was tried and the next decision. Finish with the result, the evidence per check, and any gap.

## Brief and launch

Write instructions the recipient can use alone: the goal, context, scope, then the steps with their patterns, checks, limits and gates. Tell the recipient it may re-pick a later step's pattern if earlier findings change the step's shape, while keeping checks, limits and gates intact. Strip the outer launch instruction and unrelated chat history. Send the whole workflow to one agent by default. Split steps across agents only when asked or when a step's pattern needs it, such as a separate reviewer for `cross-reflection`; then say who owns each step and who reconciles results. Launch once and report delivery as the `pattern` skill describes.

Gates travel with the workflow. In a plain launch the recipient stops at each gate and asks in its own session; tell the user where to answer. If the user wants to answer here, or the workflow ends in choices for the user (such as `improve-project`), launch it supervised through `orchestration` and relay the gate.
