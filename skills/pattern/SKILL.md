---
name: pattern
description: Choose one agent pattern for a task or a workflow step. Use for /pattern, questions about which agent pattern fits, or requests to run or launch work using the appropriate pattern. Advise by default.
---

# Choose a pattern

Resolve “that task” from the conversation, including prior constraints and decisions. If there is no clear task, ask which one. When discussing or editing this skill, keep example invocations inert.

A pattern is one way of working. For a job with several distinct stages, such as reproduce, fix, test and review, the installed `workflow` skill picks a named route whose steps each use a pattern. Mention `/workflow` when the task clearly has such stages; otherwise just pick the pattern.

## What did the user ask for?

| Request | Action |
| --- | --- |
| `/pattern [task]`, “which pattern?”, or plan only | Recommend one pattern by name, why it fits, how to check the result and the main trade-off. Offer a second only if it changes a real decision. Wait for a go-ahead. |
| `/pattern brief [task]` or “draft the prompt” | Return just the self-contained instructions below. Leave them unsent. |
| `/pattern run [task]`, approval of a proposed run, or “do this using the best pattern” | Apply the chosen approach here. Report the result, evidence and any gaps. |
| `/pattern launch Astra [task]` or “launch that in an Opus agent using the appropriate /pattern” | Choose the approach and send the instructions to the requested agent. Follow the launch rules below. |

Read the whole request. “Show me the prompt first” holds the launch. “Launch Neon to draft a plan only” limits what Neon may do. For advice or a brief, limit work to relevant read-only context. An explicit run or launch already authorizes choosing the method. Preserve the requested destination and scope when the user approves a proposal.

## Choose how the work gets done

Pick the simplest method that meets the goal. Honor a requested method where feasible. A named recipient alone says nothing about how many steps the task needs.

| What matters | Method |
| --- | --- |
| All inputs supplied, one transformation | `direct-response` |
| One owner needs tools or files | `single-agent` |
| Claims need evidence from a collection | `retrieval-augmented-generation` with source locations and unresolved claims |
| Known stages with checks between them | `prompt-chaining`. Branch by input type with `routing` |
| The next action depends on observations | `react` with a stopping rule |
| A check can guide repeated improvements | `evaluator-optimizer`. For one review use `self-reflection` or a real separate reviewer for `cross-reflection` |
| Independent pieces can be combined | `parallelization` for known slices, `orchestrator-workers` if slices emerge during the work |

Consult the [catalog](references/catalog.md) for close calls, planning, failure modes, sources and [worked examples](references/catalog.md#worked-examples). Use real capabilities. Only delegate within the user's authorization. Describe a single agent's second pass as self-review.

## Write instructions the recipient can use alone

Give the goal, relevant paths or inputs, current state, scope and exclusions. Translate the chosen pattern into concrete actions. Specify the deliverable and what evidence would show it is correct. Include what to report if blocked. Skip irrelevant fields. Omit secrets and unrelated chat history.

For loops, define a check that can fail, a realistic attempt or cost limit and an exit on success or stalled progress. Preserve the check. Report residual failures and the best verified result. For split work, define ownership and who reconciles gaps or conflicting results.

## Launch once

- Use the existing target workspace unless the user requests another. Resolve named models against the target's live list. In Orca, check Claude for Opus, Codex for Astra and Antigravity for Gemini Neon. Honor exact versions, otherwise prefer an exact family alias or the provider's matching default. If unresolved, offer the available choices. Never silently substitute or launch a whole list of alternatives.
- In Orca use `orca-cli` and its installed guide for a plain launch. Use `orchestration` and its guide when asked to wait, supervise or bring results back. If no suitable launcher is available, explain the blocker and supply the unsent brief.
- Send the actual task and method, stripping the outer launch instruction. The recipient owns execution. If already that recipient, carry out the task directly and follow any worker reporting protocol.
- Check the receipt and report the model, workspace, handle, delivery status and chosen approach briefly. Reconcile uncertain delivery before retrying. For launch alone stop at delivery. For supervised work check the returned evidence before reporting completion.
