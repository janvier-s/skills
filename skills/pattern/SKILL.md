---
name: pattern
description: Analyze a task, recommend 1–2 fitting agentic design patterns with trade-offs (grounded in agentpatterns.org's 36-pattern atlas and supplemental catalogs), and wait for user approval before executing. Use when invoked via /pattern or when the user asks which agentic pattern/workflow fits a task.
---

# Pattern Advisor (`/pattern`)

Select the simplest agentic pattern that fits the task, propose **1–2 options with trade-offs**, and **wait for approval** before executing.

Reference catalog: [references/catalog.md](./references/catalog.md) (36 patterns from [agentpatterns.org](https://agentpatterns.org/) synthesizing Anthropic, Microsoft Azure, Google Cloud, CSIRO/Data61, and LangChain/LangGraph, plus 4 supplemental patterns from Antonio Gullí and Agent Patterns Catalog).

## Step 1: Analyze the Task (No Heavy Execution Yet)

If no task was provided after `/pattern`, ask for the task in one sentence and stop.

Otherwise, assess:
1. **Goal & ambiguity** - Is the objective clear, or does it need `goal-clarification` first?
2. **Structure** - Fixed sequence, diverse intents, independent slices, open-ended exploration, or iterative quality bar?
3. **Runtime capabilities** - Do you have real tools, subagents, parallel execution, and verification commands available, or only a single-assistant pass? Never imply simulated personas are independent agents or real parallelism.
4. **Risk & verification** - Are there side effects, irreversible writes, high stakes, or external facts to verify?

## Step 2: Select 1–2 Patterns (Simplest First)

Read [references/catalog.md](./references/catalog.md) when you need exact distinctions, avoid-when rules, failure modes, or source URLs.

Quick selection rubric (start at the top and only escalate when needed):

| Task shape | Primary pattern | Look-alike to distinguish |
| --- | --- | --- |
| Self-contained, all context supplied | `direct-response` | Baseline - beat this before adding orchestration |
| Needs local/external evidence or actions | `single-agent` / `retrieval-augmented-generation` | RAG grounds facts; single-agent selects tools |
| Fixed linear stages with checks | `prompt-chaining` | Use `custom-workflow` for branches/state |
| Distinct input types need different handling | `routing` | Routing classifies once; `handoffs` transfer ownership |
| Independent slices or consensus check | `parallelization` (sectioning / voting) | Don't confuse with dynamic `orchestrator-workers` |
| Unclear requirements / high-cost ambiguity | `goal-clarification` | Pair with a workflow pattern after clarifying |
| Multi-step work needing upfront plan | `one-shot-planning` / `incremental-planning` | One-shot vs. incremental is cadence, not # of paths |
| Comparing alternative approaches | `multi-path-planning` / `debate` | Only claim independence if separate executions run |
| Unknown work packages discovered dynamically | `orchestrator-workers` | Narrower specialist call = `subagents` |
| Quality bar with measurable rubric + iteration | `evaluator-optimizer` | Single pass = `self-reflection`; separate reviewer = `cross-reflection` |
| Open-ended tool → observe → adapt loop | `react` (with `bounded-loop` / `bounded-execution`) | Always cap iterations/cost |
| Irreversible writes / approvals / safety | `human-in-the-loop` + `guardrails` | Feedback ≠ permission to act |
| Long-running / multi-session / flaky tools | `memory-management` / `exception-handling` | Supplemental patterns (S1–S2) |

You may pair a **primary execution pattern** with a **modifier** (e.g. `parallelization` + `human-in-loop` + `bounded-execution`). Keep it tight.

## Step 3: Propose & Wait for Approval

Do **not** execute edits, side-effecting commands, or subagent fan-outs yet. Present a concise recommendation:

- **Recommended:** `<Pattern Title>` (`<id>`) - category / source(s)
  - **Mode:** `runtime` (real tools/subagents) or `single-assistant` (structured adaptation)
  - **Why it fits:** 1–2 lines (+ key distinction from the nearest look-alike)
  - **Plan:** 3–6 crisp steps
  - **Trade-off & stop condition:** cost/latency/failure risk + explicit cap or approval gate
- **Alternative (if useful):** `<Pattern Title>` (`<id>`) - when to prefer it over the recommendation (usually simpler/faster or more thorough/independent)
- **End with:** a one-line prompt asking the user to approve option 1, pick option 2, or tweak (and use a crisp choice if needed).

## Step 4: Execute After Approval

Once the user approves (or explicitly asks to skip confirmation and run a named pattern):
1. State the active pattern and mode in one line.
2. Follow the pattern honestly within actual runtime capabilities:
   - Use real subagents/parallel calls only when the pattern warrants it and the runtime supports it.
   - Label single-assistant role/perspective passes honestly as structured review, not independent verification.
   - Respect stopping conditions (`bounded-execution`), guardrails, and approval gates before irreversible actions.
3. Briefly note at the end how the pattern went (any gap, hit cap, or follow-up check).

## Source Reference

Full catalog details, source links, and distinctions live in [references/catalog.md](./references/catalog.md). Live pattern pages (with diagrams and dual chat/runtime prompt templates): `https://agentpatterns.org/patterns/<id>/`.
