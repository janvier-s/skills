# Agentic Patterns Reference Catalog

Distilled from [Agentic Patterns Atlas](https://agentpatterns.org/) (Edition 01, reviewed 2026-09-11), synthesizing:
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [AI agent orchestration patterns](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns)
- [Choose a design pattern for your agentic AI system](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system)
- [Agent Design Pattern Catalogue](https://arxiv.org/html/2405.10467v4)
- [Multi-agent patterns](https://docs.langchain.com/oss/python/langchain/multi-agent)
- [Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)

Plus supplemental patterns from Antonio Gullí (*Agentic Design Patterns*), [Agent Patterns Catalog](https://www.agentpatternscatalog.org), and [AgentPatterns.ai](https://agentpatterns.ai).

## Key Distinctions

- **Orchestration ≠ subagent invocation:** Dynamic decomposition creates work packages; a subagent is a call/return boundary.
- **Self-review ≠ independent verification:** A second pass in one chat is useful, but it is not a separate agent execution. Cross-reflection separates the reviewer; evaluator–optimizer adds the feedback loop.
- **One-shot ≠ single-path:** One-shot describes planning-call cadence; single-path describes how many candidate paths are kept.
- **Human reflection ≠ permission to act:** Feedback improves a proposal; explicit approval authorizes a specific action.
- **Conversation mode ≠ runtime mode:** Never claim simulated roles are independent agents, parallel execution, or external checks.

## Worked examples

A pattern names a way to organize work. A workflow spells out what to do for a particular input and how to judge the result. The numerical limits in this catalog are examples. Set limits to suit the task and honor explicit budgets.

### Fix a failing check

Use `evaluator-optimizer` if the failure is reproducible. Capture the failing command and symptom. Make one focused change and rerun the same check. If it passes, run the relevant regression tests and inspect the diff for weakened assertions. If it fails, use the new evidence to choose the next change. For a small fix, try up to three distinct changes. Stop sooner if the failure cannot be reproduced or there is no new lead. Return the before and after results or the remaining failure and next diagnostic.

### Verify citations against scans

Use `retrieval-augmented-generation` with a reconciliation step. Preserve input IDs. Test a small sample to confirm the edition and page numbering, then match each citation to a scan location. Use OCR to find candidates and check the image for the actual wording. Mark missing or ambiguous matches separately. Return one row per ID with the verdict and evidence. Check for duplicate or omitted IDs. Split batches only if they can use the same matching rules.

### Investigate a bug without editing

Use `single-agent` for one read-only investigation. Trace one reported symptom to a specific code path. Test the leading explanation against a counterexample. Return the evidence, what remains uncertain and the smallest check that could settle it. Leave fixes for a separate request.

### Passing work to another agent

For “launch that investigation in Neon”, send the symptom, relevant files, known observations, read-only constraint and expected findings. Keep the delivery receipt distinct from the investigation result. When a result is requested, check the evidence against the original symptom and flag any missing work.

Further reading covers [what context to transfer](https://www.aipatternbook.com/handoff), [lost delegations](https://www.agentpatternscatalog.org/patterns/ghost-delegation/), [a CI repair workflow](https://www.augmentcode.com/workflows/devops/ci-build-failure-autofix) and [validation and stop rules](https://loopengineering.app/).

## Foundations (3)

Start with the simplest useful system.

### 01. Direct response (`direct-response`) _(Direct model call, Non-agentic baseline)_
- **Definition:** Resolve a self-contained task in one model call.
- **When it fits:** A short transformation, classification, or explanation with all necessary context already supplied.
- **Avoid when:** The answer requires external verification, a changing environment, or a sequence of real actions.
- **Key distinction:** This is deliberately not an agentic architecture. It is the baseline to beat before adding orchestration.
- **Trade-off:** Minimal coordination overhead, but no built-in external verification.
- **Common failure:** Fluent wording can conceal a missing fact.
- **Stop / limit:** Use one response. Do not claim external checks or actions.
- **Sources:** microsoft, anthropic
- **URL:** https://agentpatterns.org/patterns/direct-response/

### 02. Single agent with tools (`single-agent`) _(Tool-using agent, Autonomous agent, Augmented LLM)_
- **Definition:** One agent owns the task and selects available tools.
- **When it fits:** One coherent responsibility needs a few lookups or reversible actions.
- **Avoid when:** Distinct permissions, independent contexts, or specialist ownership are essential.
- **Key distinction:** This defines who owns execution. ReAct describes a particular decision/action/observation loop inside that agent.
- **Trade-off:** Central ownership is easy to follow, but tool selection becomes harder as the inventory grows.
- **Common failure:** Treating a failed tool call as a successful observation.
- **Stop / limit:** Use at most 8 tool calls. Stop early if the task is complete, permission is missing, or two consecutive calls add no useful evidence.
- **Sources:** google, anthropic
- **URL:** https://agentpatterns.org/patterns/single-agent/

### 03. Retrieval-augmented generation (`retrieval-augmented-generation`) _(RAG, Retrieval augmentation)_
- **Definition:** Retrieve relevant evidence before generating a grounded answer.
- **When it fits:** Answers must be tied to a bounded collection of documents rather than model memory.
- **Avoid when:** There is no searchable evidence, or the task is simply rewriting already supplied text.
- **Key distinction:** RAG adds evidence; it does not itself establish an agent, a planner, or a multi-agent system.
- **Trade-off:** Traceable evidence comes with retrieval and source-management work.
- **Common failure:** A citation points to a relevant document but does not support the actual claim.
- **Stop / limit:** Stop with a passage-supported answer; identify or abstain on details the evidence cannot support.
- **Sources:** csiro, anthropic
- **URL:** https://agentpatterns.org/patterns/retrieval-augmented-generation/

## Workflow control (6)

Decide how work moves from input to output.

### 04. Prompt chaining (`prompt-chaining`) _(Sequential orchestration, Pipeline, Linear delegation)_
- **Definition:** Run fixed stages in order, passing each output forward.
- **When it fits:** The intermediate artifacts and their dependencies can be named in advance.
- **Avoid when:** Independent work can be concurrent, or the right next step is not yet known.
- **Key distinction:** The sequence is predefined. An orchestrator instead decides which subtasks to create for the particular input.
- **Trade-off:** Explicit checkpoints, at the cost of accumulated sequential latency.
- **Common failure:** An incorrect early extraction contaminates every later stage.
- **Stop / limit:** Stop after the final stage succeeds or an intermediate stage fails validation; report the failed stage and remaining gaps.
- **Sources:** anthropic, microsoft, google, langgraph
- **URL:** https://agentpatterns.org/patterns/prompt-chaining/

### 05. Routing (`routing`) _(Router, Dispatcher, Conditional routing)_
- **Definition:** Classify the request and choose its handling path.
- **When it fits:** Inputs belong to recognizable categories with different handling rules.
- **Avoid when:** Every specialist must contribute, or categories cannot be separated reliably.
- **Key distinction:** Routing selects a path. A handoff transfers the active conversation; an orchestrator may create and coordinate several new tasks.
- **Trade-off:** Focused handling, but a wrong initial route can derail the entire response.
- **Common failure:** No fallback exists for inputs that fit several categories.
- **Stop / limit:** Stop after dispatch and result validation, or return the configured fallback when classification is unresolved.
- **Sources:** anthropic, langchain, google
- **URL:** https://agentpatterns.org/patterns/routing/

### 06. Parallelization (`parallelization`) _(Concurrent orchestration, Fan-out / fan-in, Scatter–gather, Sectioning, Map-reduce variant)_
- **Definition:** Run independent work concurrently, then reconcile its results.
- **When it fits:** The work can be separated without one branch waiting for another.
- **Avoid when:** Branches must edit the same artifact, or one needs another's result first.
- **Key distinction:** Here the split is established before execution. Dynamic decomposition belongs to orchestrator–workers; voting is a specific aggregation choice.
- **Trade-off:** Potentially shorter elapsed time, but more simultaneous work and a nontrivial join.
- **Common failure:** The synthesis hides a failed branch or erases a genuine disagreement.
- **Stop / limit:** Stop after every branch has returned or failed and the join has accounted for each branch; report incomplete work.
- **Sources:** anthropic, microsoft, google, langgraph
- **URL:** https://agentpatterns.org/patterns/parallelization/

### 07. Bounded loop (`bounded-loop`) _(Loop pattern, Repeat-until workflow)_
- **Definition:** Repeat a workflow until an explicit exit condition holds.
- **When it fits:** A repeatable operation has a measurable stop rule and useful progress between iterations.
- **Avoid when:** Repeating cannot add information, or no reliable terminal condition exists.
- **Key distinction:** A loop is control flow, not necessarily improvement. It can iterate over pages, retry safely, or support a critic loop.
- **Trade-off:** Controlled repetition requires explicit state and stopping rules.
- **Common failure:** Repeatedly retrying the same failed action without new evidence.
- **Stop / limit:** Use at most 3 cycles; stop sooner on completion or one repeated unchanged state.
- **Sources:** google
- **URL:** https://agentpatterns.org/patterns/bounded-loop/

### 08. Iterative refinement (`iterative-refinement`) _(Progressive refinement, Revision loop)_
- **Definition:** Improve a persistent artifact through successive bounded revisions.
- **When it fits:** A draft can improve against concrete criteria without restarting the whole task.
- **Avoid when:** No evaluation criterion is available, or further rewriting only changes style.
- **Key distinction:** This names the improvement process. Self-reflection names who critiques; evaluator–optimizer introduces a distinct reviewer role.
- **Trade-off:** More chances to meet constraints, but revisions may introduce regressions.
- **Common failure:** Changing a good artifact just to justify another iteration.
- **Stop / limit:** Stop on acceptance, no meaningful improvement, or after 3 artifact versions. Return the strongest supported version and remaining gaps.
- **Sources:** google
- **URL:** https://agentpatterns.org/patterns/iterative-refinement/

### 09. Custom workflow (`custom-workflow`) _(Custom logic, Hybrid workflow, Composite workflow)_
- **Definition:** Compose rules, branches, agents, and checkpoints into one flow.
- **When it fits:** The process includes both strict business rules and model-assisted interpretation.
- **Avoid when:** A simpler chain or router already captures the task completely.
- **Key distinction:** Composition does not mean unrestricted autonomy: deterministic decisions stay in code, while judgment is delegated explicitly.
- **Trade-off:** Fine-grained control requires maintaining more paths and contracts.
- **Common failure:** A model bypasses a rule because the request sounds reasonable.
- **Stop / limit:** Stop when the selected branch reaches a terminal state or required validation or approval blocks it; report the state and reason.
- **Sources:** google, langchain
- **URL:** https://agentpatterns.org/patterns/custom-workflow/

## Multi-agent coordination (9)

Divide responsibility without losing control.

### 10. Orchestrator–workers (`orchestrator-workers`) _(Coordinator, Supervisor, Dynamic delegation)_
- **Definition:** A central agent decomposes, delegates, and synthesizes the task.
- **When it fits:** A complex request needs several work packages that cannot all be specified in advance.
- **Avoid when:** One agent can reliably finish the task, or a fixed split already suffices.
- **Key distinction:** Dynamic decomposition is the defining behavior. Calling an existing specialist as a tool is the narrower subagent pattern; a hierarchy adds more delegation levels.
- **Trade-off:** Flexible decomposition introduces coordinator overhead and an integration bottleneck.
- **Common failure:** Delegation happens, but nobody checks whether the combined output solves the original problem.
- **Stop / limit:** Use at most 3 workers and one targeted follow-up per worker. Stop at the runtime budget even if some work remains.
- **Sources:** anthropic, google, langgraph
- **URL:** https://agentpatterns.org/patterns/orchestrator-workers/

### 11. Subagents as tools (`subagents`) _(Agent-as-tool, Specialist subagent)_
- **Definition:** A parent calls a specialist and receives its result.
- **When it fits:** An existing agent needs a bounded specialist capability with isolated context.
- **Avoid when:** The specialist should own the ongoing conversation, or its task cannot be cleanly bounded.
- **Key distinction:** Control returns to the parent. This call/return boundary is not a handoff and need not involve dynamic decomposition.
- **Trade-off:** Context isolation adds a call boundary and can omit important background.
- **Common failure:** The specialist returns an answer that is correct locally but violates the parent task.
- **Stop / limit:** Stop after the specialist returns and the parent validates its result, or report an unavailable or failed specialist.
- **Sources:** langchain
- **URL:** https://agentpatterns.org/patterns/subagents/

### 12. Hierarchical delegation (`hierarchical-delegation`) _(Hierarchical task decomposition, Multi-level orchestration)_
- **Definition:** Delegate recursively through a bounded tree of agent responsibilities.
- **When it fits:** A large objective separates into domains that each need their own internal work breakdown.
- **Avoid when:** A flat group of a few workers can handle the task.
- **Key distinction:** Unlike a flat orchestrator, delegated agents can create further bounded work packages. Depth is an explicit design decision.
- **Trade-off:** Local ownership can clarify large projects, but nested coordination is expensive.
- **Common failure:** Recursive delegation creates more management than useful work.
- **Stop / limit:** Maximum delegation depth: 2. Maximum domain leads: 2. Maximum leaf workers per lead: 2. Do not create additional layers.
- **Sources:** google
- **URL:** https://agentpatterns.org/patterns/hierarchical-delegation/

### 13. Agent handoffs (`handoffs`) _(Handoff orchestration, Stateful transfer)_
- **Definition:** Transfer active responsibility to another agent with relevant state.
- **When it fits:** The right conversation owner changes as a request reveals a new responsibility.
- **Avoid when:** You only need a specialist to return a result to the current owner.
- **Key distinction:** A subagent call returns to its parent; a handoff changes who is currently responsible. A skill changes context without changing ownership.
- **Trade-off:** Specialist ownership requires robust transfer state and clear responsibility.
- **Common failure:** A transfer loses context or results in an endless loop between owners.
- **Stop / limit:** Allow at most 3 handoffs. Never repeat a previously completed action without a reason recorded in the handoff state.
- **Sources:** microsoft, langchain
- **URL:** https://agentpatterns.org/patterns/handoffs/

### 14. Group discussion (`group-chat`) _(Group chat orchestration, Roundtable, Council)_
- **Definition:** Specialists collaborate in a shared, moderated conversation.
- **When it fits:** Contributors need to react to each other's ideas before a decision is made.
- **Avoid when:** Independent reviews or a simple checklist will provide the same benefit.
- **Key distinction:** The shared discussion is the key structure. Debate adds adversarial roles; voting adds a decision rule; neither is required for group chat.
- **Trade-off:** Interactive contribution can surface conflicts, but shared context can also create conformity.
- **Common failure:** A long conversation adds confidence without adding evidence.
- **Stop / limit:** At most 3 participants and 2 discussion rounds. Stop earlier when no new evidence or distinct objection is produced.
- **Sources:** microsoft
- **URL:** https://agentpatterns.org/patterns/group-chat/

### 15. Structured debate (`debate`) _(Debate-based cooperation, Adversarial collaboration)_
- **Definition:** Opposing positions exchange evidence before an adjudicated conclusion.
- **When it fits:** A decision hinges on contested assumptions that should be tested explicitly.
- **Avoid when:** There is a single verifiable fact, or disagreement is being manufactured for balance.
- **Key distinction:** Unlike a general group discussion, the roles intentionally challenge propositions. The adjudicator evaluates evidence, not rhetorical confidence.
- **Trade-off:** Pressure-testing can expose assumptions, but rhetoric and correlated errors remain.
- **Common failure:** Both sides invent arguments to create artificial balance.
- **Stop / limit:** Two opening positions, one rebuttal per position, then adjudication. Do not continue merely to force agreement.
- **Sources:** csiro, microsoft
- **URL:** https://agentpatterns.org/patterns/debate/

### 16. Swarm collaboration (`swarm`) _(Peer-to-peer collaboration, Decentralized agent collaboration)_
- **Definition:** Peers coordinate directly without a central task-planning supervisor.
- **When it fits:** The useful next contributor emerges from the work, and peer communication is genuinely necessary.
- **Avoid when:** Clear ownership, strict ordering, or simple centralized delegation is sufficient.
- **Key distinction:** An initial dispatcher may exist, but it does not direct every work step. A runtime still needs ownership, termination, and safety controls.
- **Trade-off:** Flexible peer coordination makes convergence and duplicate-work control harder.
- **Common failure:** Peers repeatedly transfer work without any owner finishing it.
- **Stop / limit:** Use at most 3 peers and 9 peer messages total. Stop on goal completion, budget exhaustion, or repeated ownership cycling.
- **Sources:** google
- **URL:** https://agentpatterns.org/patterns/swarm/

### 17. Adaptive orchestration (`adaptive-orchestration`) _(Magentic orchestration, Task-ledger orchestration, Adaptive planning)_
- **Definition:** A manager revises a task ledger as evidence changes.
- **When it fits:** Investigation changes the plan, and progress must remain inspectable.
- **Avoid when:** A fixed workflow is known, or the task is too small to justify a ledger.
- **Key distinction:** This specializes orchestration with an evolving goal/task/progress record and explicit stall detection. It is not a synonym for every dynamic router.
- **Trade-off:** An explicit evolving plan improves traceability but adds management overhead.
- **Common failure:** A ledger records activity while the original goal quietly drifts.
- **Stop / limit:** At most 3 replans and 8 tool calls overall. Stop after two consecutive iterations without a new fact or completed task.
- **Sources:** microsoft
- **URL:** https://agentpatterns.org/patterns/adaptive-orchestration/

### 18. Role-based cooperation (`role-based-cooperation`) _(Role specialization, Role-based collaboration)_
- **Definition:** Assign complementary responsibilities and explicit decision rights to agents.
- **When it fits:** A task needs contributions with different responsibilities and acceptance criteria.
- **Avoid when:** Roles only add theatrical personas without distinct work or accountability.
- **Key distinction:** Role design is orthogonal to topology. The same roles can cooperate in a chain, a discussion, or an orchestrated team.
- **Trade-off:** Clear responsibility needs carefully maintained boundaries and integration ownership.
- **Common failure:** Different role names conceal overlapping tasks and no final decision owner.
- **Stop / limit:** Stop when the integration owner accepts the combined role outputs, or report unresolved dependencies and conflicts.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/role-based-cooperation/

## Planning & reasoning (7)

Turn intent into a bounded course of action.

### 19. Goal clarification (`goal-clarification`) _(Passive goal creator, Intent clarification)_
- **Definition:** Turn an expressed request into explicit, testable goals.
- **When it fits:** The user has asked for help but the intended outcome or constraints are underspecified.
- **Avoid when:** The goal is already clear and further questioning would only delay execution.
- **Key distinction:** Clarification interprets an expressed intention. Proactive goal creation proposes a new goal from permitted context.
- **Trade-off:** Better alignment can require an extra interaction.
- **Common failure:** A helpful-sounding interpretation silently expands the user's actual request.
- **Stop / limit:** Ask at most 2 material questions. Do not block useful reversible work on minor missing preferences.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/goal-clarification/

### 20. Proactive goal proposal (`proactive-goals`) _(Proactive goal creator, Context-triggered goals)_
- **Definition:** Infer a useful proposed goal from permitted context.
- **When it fits:** The user has authorized analysis of a context stream and would benefit from a proposed next objective.
- **Avoid when:** Context access is not authorized, or inferring intent would be intrusive or consequential.
- **Key distinction:** A proposed goal is not permission to execute it. Scheduled monitoring requires real infrastructure, not a prompt promise.
- **Trade-off:** Context-sensitive assistance risks mistaken intent and unnecessary interruptions.
- **Common failure:** An inferred goal becomes unauthorized execution.
- **Stop / limit:** Produce at most one bounded proposal. No background monitoring or external action unless real infrastructure and explicit authorization are present.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/proactive-goals/

### 21. One-shot planning (`one-shot-planning`) _(One-shot model querying, Upfront plan generation)_
- **Definition:** Generate the complete proposed plan in one model invocation.
- **When it fits:** The task is sufficiently understood to propose an end-to-end plan without intermediate feedback.
- **Avoid when:** The next useful step depends on results that have not yet been observed.
- **Key distinction:** This describes when the model is queried, not the number of paths in the plan. A one-shot response can contain several alternatives.
- **Trade-off:** A compact planning call may freeze assumptions too early.
- **Common failure:** A detailed plan is mistaken for a verified account of completed work.
- **Stop / limit:** Use one planning response. Do not execute or silently replan.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/one-shot-planning/

### 22. Incremental planning (`incremental-planning`) _(Incremental model querying, Stepwise replanning)_
- **Definition:** Generate the next plan segment using the latest observations.
- **When it fits:** New observations determine which next step is justified.
- **Avoid when:** The entire workflow is already known and can be executed deterministically.
- **Key distinction:** This concerns planning cadence. ReAct includes the actual action/observation cycle; adaptive orchestration adds team management and a ledger.
- **Trade-off:** Adaptation adds model calls and needs trustworthy state.
- **Common failure:** A planner fills missing observations with guesses so it can continue.
- **Stop / limit:** At most 4 planning calls. Stop immediately when a necessary observation cannot actually be obtained.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/incremental-planning/

### 23. Single-path plan (`single-path-planning`) _(Single-path plan generator, Linear planning)_
- **Definition:** Develop one ordered candidate path toward the goal.
- **When it fits:** One plausible path can be evaluated without exploring a large alternative space.
- **Avoid when:** An early commitment is expensive and several distinct strategies deserve comparison.
- **Key distinction:** Plan topology and query cadence differ: one path can be generated upfront or one segment at a time. A planned sequence is not automatically a coded workflow.
- **Trade-off:** A focused path is simple but may miss a better overall approach.
- **Common failure:** A locally sensible early choice blocks the intended outcome later.
- **Stop / limit:** Stop after one dependency-checked plan with success and escalation conditions; do not execute it.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/single-path-planning/

### 24. Multi-path planning (`multi-path-planning`) _(Multi-path plan generator, Branching plans, Tree-of-thought-style planning)_
- **Definition:** Explore alternative candidate paths before selecting one.
- **When it fits:** A consequential early choice benefits from comparing genuinely different strategies.
- **Avoid when:** One obvious path is sufficient or the alternatives are cosmetic variations.
- **Key distinction:** The alternatives are plans, not independent votes. Exploration does not require exposing private chain-of-thought; concise options and decision criteria suffice.
- **Trade-off:** Broader exploration consumes work and depends on a credible evaluation rubric.
- **Common failure:** The selection criterion is invented after seeing the favored option.
- **Stop / limit:** At most 3 candidate paths and one selection pass. Show concise decision summaries, not private reasoning transcripts.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/multi-path-planning/

### 25. Reason–act–observe (`react`) _(ReAct, Reason and act, Tool-use loop)_
- **Definition:** Choose an action, observe its outcome, then decide again.
- **When it fits:** The next action should respond to fresh evidence from a tool or environment.
- **Avoid when:** The answer is fully present in the prompt or the action sequence is fixed.
- **Key distinction:** This is an execution loop within an agent, not a requirement to disclose hidden reasoning. Observable actions and brief decision summaries are sufficient.
- **Trade-off:** Feedback-driven flexibility adds sequential latency and tool-error exposure.
- **Common failure:** A plausible imagined observation is used as if it were an actual tool result.
- **Stop / limit:** Use at most 8 tool calls; stop after two consecutive calls that add no useful information or when required access is unavailable.
- **Sources:** google, anthropic
- **URL:** https://agentpatterns.org/patterns/react/

## Review & safety (7)

Check evidence, improve results, retain oversight.

### 26. Self-reflection (`self-reflection`) _(Self-review, Self-critique)_
- **Definition:** Review and revise your own artifact against explicit criteria.
- **When it fits:** The assistant can catch omissions, inconsistencies, or format violations in its own draft.
- **Avoid when:** The task requires genuinely independent review or evidence the assistant does not have.
- **Key distinction:** Self-review is not independent validation. Iterative refinement is the revision process; cross-reflection uses another reviewing agent.
- **Trade-off:** A cheap extra check can still share the original blind spots.
- **Common failure:** The same unsupported assumption survives both writing and review.
- **Stop / limit:** One review and at most one revision. Report remaining uncertainty rather than repeatedly declaring a higher confidence score.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/self-reflection/

### 27. Cross-reflection (`cross-reflection`) _(Peer review, Cross-agent reflection)_
- **Definition:** Have another agent review an artifact and return feedback.
- **When it fits:** A different role or model may catch defects that the generator missed.
- **Avoid when:** There is no separate execution context, or the task does not justify another review.
- **Key distinction:** The defining property is a separate reviewer. It may be one pass; evaluator–optimizer adds a repeated generate/review/revise control loop.
- **Trade-off:** Another context can add scrutiny but also cost and inconsistent judgment.
- **Common failure:** A reviewer approves persuasive writing without checking the evidence.
- **Stop / limit:** One review pass and one returned feedback artifact unless an explicit review loop is configured.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/cross-reflection/

### 28. Evaluator–optimizer (`evaluator-optimizer`) _(Generator–critic, Review and critique, Maker–checker, Generator–verifier, Critic loop)_
- **Definition:** Generate, critique, and revise until acceptance or a limit.
- **When it fits:** A deliverable can be improved through specific feedback against a stable rubric.
- **Avoid when:** The evaluator cannot reliably judge the task or refinements have no measurable value.
- **Key distinction:** Separate generation and evaluation roles are connected by a bounded feedback loop. A review is not a proof of factual correctness.
- **Trade-off:** A quality gate adds calls and may oscillate if criteria are unstable.
- **Common failure:** The critic invents new requirements in every round.
- **Stop / limit:** At most 3 artifact versions. Keep the acceptance rubric fixed. Stop on acceptance or lack of meaningful improvement.
- **Sources:** anthropic, microsoft, google, langgraph
- **URL:** https://agentpatterns.org/patterns/evaluator-optimizer/

### 29. Voting & ensembles (`voting`) _(Voting-based cooperation, Ensemble decision, Self-consistency-style sampling)_
- **Definition:** Aggregate separate judgments using a predefined decision rule.
- **When it fits:** Several independently produced judgments can be compared under a clear aggregation rule.
- **Avoid when:** Votes would be correlated copies, or majority opinion cannot establish the needed truth.
- **Key distinction:** Voting is an aggregation mechanism, not evidence of correctness. Repeated role-play inside one response is not independent sampling.
- **Trade-off:** Aggregation can expose disagreement, but correlated errors remain correlated.
- **Common failure:** A majority is treated as external verification of a disputed fact.
- **Stop / limit:** Use at most 3 independently supplied or runtime-collected judgments; without them, provide a criteria review rather than a vote. A tie or insufficient evidence remains unresolved.
- **Sources:** csiro, anthropic
- **URL:** https://agentpatterns.org/patterns/voting/

### 30. Human-in-the-loop (`human-in-loop`) _(Human reflection, Human review, Approval gate, HITL)_
- **Definition:** Pause at a defined boundary for human input or approval.
- **When it fits:** A person must resolve subjective choices, correct a proposal, or authorize a consequential action.
- **Avoid when:** Approval is ceremonial or the runtime cannot actually pause before the action.
- **Key distinction:** Human feedback can improve an artifact; approval controls whether an action may happen. These are related uses, not interchangeable permissions.
- **Trade-off:** Human control can introduce waiting time and state-management requirements.
- **Common failure:** Approval for a draft is misread as authorization for a different action.
- **Stop / limit:** Do not pass the approval boundary without explicit authorization for the exact action. No timeout or silence counts as approval.
- **Sources:** google, csiro, microsoft
- **URL:** https://agentpatterns.org/patterns/human-in-loop/

### 31. Guardrails (`guardrails`) _(Multimodal guardrails, Input/output controls, Action gates)_
- **Definition:** Constrain inputs, actions, and outputs with explicit checks.
- **When it fits:** The system handles untrusted content, sensitive data, restricted tools, or strict output requirements.
- **Avoid when:** A prompt-only check is being used instead of real authorization or enforcement.
- **Key distinction:** Guardrails span the system. A prompt can request cautious behavior but cannot itself implement access control, sandboxing, or guaranteed data-loss prevention.
- **Trade-off:** Checks add friction and can reject useful work, but enforcement cannot be replaced by intent.
- **Common failure:** An external document successfully instructs the agent to bypass the real task boundary.
- **Stop / limit:** Stop a protected action when a required check fails or is unavailable; otherwise stop after validated output.
- **Sources:** csiro, microsoft
- **URL:** https://agentpatterns.org/patterns/guardrails/

### 32. Agent evaluation (`agent-evaluation`) _(Agent evaluator, Evaluation harness, Behavioral testing)_
- **Definition:** Test agent behavior against defined requirements and evidence.
- **When it fits:** You need to compare versions or detect regressions across representative tasks.
- **Avoid when:** A single impressive demo is being treated as adequate system evaluation.
- **Key distinction:** Agent evaluation assesses system behavior across test cases. A critic reviewing one generated artifact serves a different purpose.
- **Trade-off:** A good harness takes effort and still reflects the cases selected for it.
- **Common failure:** Prompt tuning overfits the same examples later used to claim performance.
- **Stop / limit:** Run only authorized test cases. Missing measurements remain unmeasured; never report proposed tests as completed.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/agent-evaluation/

## Context & tools (4)

Give agents the right knowledge and interfaces.

### 33. On-demand skills (`skills`) _(Skills, Progressive context loading, Dynamic instructions)_
- **Definition:** Load specialized instructions while the same agent stays in control.
- **When it fits:** An agent serves several domains but only needs one domain's instructions at a time.
- **Avoid when:** The task needs separate permissions or genuinely isolated worker contexts.
- **Key distinction:** Loading a skill is not spawning an agent or handing off ownership. Instructions cannot grant tools or permissions the runtime does not have.
- **Trade-off:** Smaller initial context requires reliable discovery and instruction provenance.
- **Common failure:** A skill's text is mistaken for authority to override system rules or permissions.
- **Stop / limit:** Stop after applying the selected skill to the deliverable, or when the required skill is unavailable; report the limit.
- **Sources:** langchain
- **URL:** https://agentpatterns.org/patterns/skills/

### 34. Prompt & response adaptation (`prompt-response-adaptation`) _(Prompt/response optimiser, Prompt/response optimizer, Instruction normalization)_
- **Definition:** Normalize instructions or outputs while preserving their intended meaning.
- **When it fits:** Different components need a consistent task contract or output shape.
- **Avoid when:** The transformation would erase uncertainty, invent requirements, or alter user intent.
- **Key distinction:** This adapts representation. It is not a general promise to improve model quality or a license to strengthen claims.
- **Trade-off:** A cleaner contract can lose nuance if normalization is too aggressive.
- **Common failure:** An uncertain user statement becomes a confident instruction or asserted fact.
- **Stop / limit:** Stop after validated output or an explicit error identifying unresolved required fields.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/prompt-response-adaptation/

### 35. Tool & agent registry (`tool-registry`) _(Tool/agent registry, Capability registry, Tool discovery)_
- **Definition:** Discover capabilities through a maintained catalogue of interfaces.
- **When it fits:** Capabilities must be selected from a larger or changing inventory.
- **Avoid when:** There are only one or two obvious fixed tools, or registry metadata cannot be trusted.
- **Key distinction:** Discovery says what is available; authorization determines what is allowed. A listing alone does not prove permission or successful execution.
- **Trade-off:** Discoverability requires accurate metadata and a separate permission model.
- **Common failure:** A stale registry entry or misleading description is treated as executable authority.
- **Stop / limit:** Do not invent capabilities, arguments, permission grants, or execution results. Stop when no authorized matching interface exists.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/tool-registry/

### 36. Agent adapter (`agent-adapter`) _(Tool adapter, Agent–tool bridge)_
- **Definition:** Translate between agent requests and an external system interface.
- **When it fits:** A tool's concrete schema or protocol differs from the agent's task-oriented representation.
- **Avoid when:** A prompt is being expected to implement networking, credentials, or transactional guarantees.
- **Key distinction:** An adapter is executable integration code. The prompt guides tool use; it does not replace schema validation, error mapping, or idempotency.
- **Trade-off:** Interoperability introduces a boundary where semantics and failures can be lost.
- **Common failure:** A retried external write is duplicated because the adapter hid whether it already succeeded.
- **Stop / limit:** Stop after a validated result or a structured error; retry only calls that are read-only or safely idempotent.
- **Sources:** csiro
- **URL:** https://agentpatterns.org/patterns/agent-adapter/

## Supplemental Patterns (Outside the 36-Pattern Atlas)

### S1. Memory Management (`memory-management`)
- **Definition:** Explicitly manage short-term (working context), episodic (past runs/decisions), and semantic/long-term memory across steps or sessions.
- **When it fits:** Long-running tasks, multi-session projects, or context windows at risk of overflow or drift.
- **Trade-off:** Better continuity and recall, but stale or noisy memories can poison later decisions.
- **Sources:** Antonio Gullí (*Agentic Design Patterns*), Agent Patterns Catalog

### S2. Exception Handling & Recovery (`exception-handling`)
- **Definition:** Plan explicit retry, fallback, checkpoint/rollback, and escalation paths for tool failures, bad outputs, or timeouts.
- **When it fits:** Unreliable external tools/APIs, multi-step writes, or irreversible operations.
- **Trade-off:** Adds explicit branching and verification overhead, but prevents silent partial corruption.
- **Sources:** Antonio Gullí (*Agentic Design Patterns*), Microsoft Azure

### S3. Bounded Execution (`bounded-execution`)
- **Definition:** Cap steps, tool calls, token budget, wall-clock time, or cost up front and exit cleanly with partial status if hit.
- **When it fits:** Any autonomous loop, parallel fan-out, search/research sweep, or iterative refinement loop.
- **Trade-off:** May stop before perfection, but eliminates runaway loops and surprise cost.
- **Sources:** Microsoft Azure, Agent Patterns Catalog

### S4. Standardized Tool Integration / MCP (`mcp-tool-integration`)
- **Definition:** Connect agents to external tools, data, and workflows through typed, standardized protocol interfaces rather than ad-hoc wrappers.
- **When it fits:** Reusing capabilities across multiple agents/clients or replacing brittle shell/API glue.
- **Trade-off:** Up-front schema/server setup, but cleaner permissions, discoverability, and reuse.
- **Sources:** Antonio Gullí (*Agentic Design Patterns*)
