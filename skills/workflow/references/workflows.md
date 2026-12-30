# Workflow catalog

Each entry lists when to use it, its steps, the default pattern for each step and the check that ends the step. Pattern IDs come from the installed `pattern` skill's [catalog](../../pattern/references/catalog.md). Defaults are starting points: re-pick a step's pattern when the task changes its shape.

Gates marked **gate** need the user's go-ahead. Always gate commit (unless the user or project guidance allows it), merge, push, deploy, delete, publishing, sending messages and spending money, even when no gate is listed. "Bounded" means: `react` up to 10 actions, unless a step says otherwise.

Sources: [Augment workflows](https://www.augmentcode.com/workflows) (A), [Loop Engineering templates](https://loopengineering.app/) (L), [Encyclopedia of Agentic Coding Patterns](https://www.aipatternbook.com/) (P), [Agent Patterns Catalog](https://www.agentpatternscatalog.org/patterns/) (C).

Contents: Start and plan · Build · Fix · Review · Improve · Migrate · Ship · Research and content · Ongoing work

## Start and plan

### `new-task` Start a task
Use when: a new piece of work with a fuzzy edge and no better fit. Source: P (Brief, Acceptance Criteria).
1. Frame: goal, inputs, what done looks like. `goal-clarification`. Done when: one observable success check is written; ask one question only if it changes the scope.
2. Look: what already exists. `single-agent`. Done when: related files, prior work and constraints are listed.
3. Plan: the few steps. `one-shot-planning`. Done when: each step has a check.
4. Do. Pattern per step (`single-agent` by default). Done when: each step's check passes.
5. Verify against step 1's check. `self-reflection`, or `cross-reflection` if risky. Done when: evidence is shown.

### `spec-to-plan` Idea to spec and task list
Use when: a brief, request or thread must become a plan before anyone builds. Source: A (Spec intake to RFC, ADR and ticket breakdown; Meeting notes to PR).
1. Collect the ask and its sources. `retrieval-augmented-generation`. Done when: every requirement points to where it came from.
2. Check it against the project as it is. `single-agent`. Done when: affected parts and conflicts are named.
3. Draft spec with acceptance criteria and test approach. `one-shot-planning`. Done when: each criterion can be tested.
4. Split into tasks, each one deliverable alone. `prompt-chaining`. Done when: tasks have owners or order and no overlap.
5. **gate** Review with the user. `human-in-loop`.

### `large-feature` Design doc to shipped feature
Use when: work too big for one change, such as a large feature or a multi-part rewrite. Source: A (Design doc to shipped feature; Epic decomposition and parallel agent orchestration).
1. Write the design and split it into waves of independent tasks. `one-shot-planning`. Done when: each wave's tasks touch separate files.
2. **gate** Approve the design. `human-in-loop`.
3. Run a wave. `orchestrator-workers` (or `parallelization` if tasks are fixed). Done when: each task meets its own check.
4. Review the wave as a whole. `cross-reflection`. Done when: conflicts and gaps are resolved by the coordinator.
5. Replan the next wave from what was learned. `incremental-planning`. Stop when all waves pass or a wave fails twice.

## Build

### `task-to-change` Task to reviewed change
Use when: one ticket, issue or clear request to implement. Source: A (Ticket or task to a merged PR), L (Maker-Checker Loop).
1. Triage: small change or real design decision? `routing`. Done when: the path is chosen.
2. **gate** If a design decision: short spec for approval. `human-in-loop`.
3. Implement on a branch or in place, following project patterns. `single-agent`. Done when: the change builds.
4. Test loop. `evaluator-optimizer`, up to 3 tries. Done when: relevant tests pass and a new test covers the change.
5. Review the diff. `cross-reflection`. Done when: reviewer finds no blocking issue and no weakened checks.
6. **gate** Commit, push or merge only as the user allows.

### `ui-change` Design to working interface
Use when: a mockup, screenshot or described UI must be built or fixed. Source: A (Figma design to production code; Accessibility audit), P (Affordance, Accessibility).
1. Read the design and existing components and tokens. `single-agent`. Done when: reuse is decided.
2. Build. `single-agent`.
3. Visual loop: screenshot, compare with the design, adjust. `evaluator-optimizer`, up to 4 rounds. Done when: no visible difference that matters.
4. Check keyboard use, contrast, labels and both languages if any. `guardrails`. Done when: no failures left or each is listed.
5. **gate** Show screenshots before shipping.

## Fix

### `fix-bug` Bug to verified fix
Use when: something behaves wrong and the user wants it fixed. Source: A (Customer escalation to product fix), L (Bug Fix).
1. Reproduce with the smallest case. `react`, bounded. Done when: the failure is seen, or stop and report what was tried.
2. Find the cause: list 2 or 3 explanations and test each. `multi-path-planning`. Done when: one is proven by evidence.
3. Fix with the smallest change. `evaluator-optimizer`, up to 3 tries. Done when: the repro passes.
4. Guard: add a regression test and run the related suite. `single-agent`. Done when: the new test failed before and passes now.
5. Review the diff for shortcuts. `cross-reflection`. Done when: no deleted or weakened checks.
6. **gate** Commit only as the user allows.

### `fix-check` Failing check to green
Use when: a test, build, lint or CI job fails. Source: L (CI Failure Fix Loop), A (CI build failure autofix; Flaky test auto-quarantine).
1. Read the latest failure, recent changes and comments. `single-agent`. Done when: the exact failing command is known.
2. Classify: real bug, flaky or environment. `routing`. Flaky: run it several times and report; do not "fix" by skipping.
3. Fix loop. `evaluator-optimizer`, up to 5 tries. Done when: the failing command passes, then the full required checks pass.
4. Independent check. `cross-reflection`. Rejects: deleted tests, skipped checks, unrelated edits.
5. Run note: error, files changed, checks run, next action. `memory-management`.

### `diagnose` Investigate without editing
Use when: the user wants the cause, not a fix yet; also alerts and incidents. Source: A (Incident root-cause correlation; Alert to root-cause analysis).
1. Collect evidence around the symptom: logs, recent changes, data. `react`, bounded. Done when: a timeline exists.
2. Form up to 3 hypotheses and test them in turn or in parallel. `multi-path-planning` or `parallelization`. Done when: each is supported, ruled out or open.
3. Report ranked causes with evidence and the next check that would decide. `single-agent`. Read-only throughout.
4. **gate** Any fix goes through the fitting workflow after approval, such as `fix-bug` or `speed-up`.

## Review

### `review-change` Review a change
Use when: a diff, branch or PR needs review. Source: A (Automated deep review; Risk-triaged pair review; PR review triage).
1. Triage risk: size, touched areas, security, data. `routing`. Low risk: a quick pass only.
2. Read end to end against project conventions. `cross-reflection` (a separate agent or the user, not the author). Done when: findings are tagged blocking, should-fix or nit, each with file and line.
3. For high risk, a second reviewer with a different focus. `parallelization`. Done when: findings are merged without duplicates.
4. Verdict: approve, request changes or hand to a human.

### `spec-check` Does the work meet the ask?
Use when: checking that finished work, often an agent's, did what was asked. Source: A (PR spec-adherence checker), L (Quality Checker Loop).
1. List the acceptance criteria from the ask. `goal-clarification`.
2. Check each against the actual result, not the summary. `cross-reflection`. Done when: each is met, partial or missing, with evidence.
3. Report gaps and the smallest work to close them.

### `design-review` Review a plan before building
Use when: a plan or design should be challenged before code starts; includes security design. Source: A (Architecture review before implementation; Threat model from PRD or RFC), P (Threat Model, Tradeoff).
1. Map the plan onto the current structure, data and boundaries. `single-agent`.
2. Challenge it from separate angles: structure, data safety, failure and rollback, security and misuse. `parallelization` or `debate`. Done when: each risk has a concrete case.
3. Recommend changes and the checks the build must pass. `one-shot-planning`.

### `security-review` Security pass
Use when: looking for vulnerabilities in code, settings or dependencies. Source: A (OWASP vulnerability scanner; License compliance audit; Secret rotation), P (Least Privilege, Prompt Injection).
1. Map entry points, secrets, trust boundaries and AI tool access. `single-agent`.
2. Probe by category in a safe copy. `parallelization`. Done when: each finding has a repro or is marked unproven.
3. Dedupe and rank by severity. `self-reflection`.
4. **gate** Fixes go through `fix-bug`.

## Improve

### `improve-project` Find the next best improvements
Use when: "what should we do next?" or "improve this project". Source: A (Backlog scrub; AI-assisted backlog prioritization; Codebase health scorecard), C (proactive goals).
1. Read the project's guidance, backlog, recent changes and open issues. `retrieval-augmented-generation`.
2. Check promising leads against the real code or output; catch stale plans and half-built features. `react`, bounded. Done when: each lead is confirmed or dropped.
3. Rank up to 3 by user benefit, confidence, effort and risk. `one-shot-planning`. Done when: each has evidence, size and an acceptance check.
4. **gate** Stop with numbered choices. A chosen item continues as `task-to-change`.

### `cleanup` Simplify and remove debt
Use when: dead code, duplication, old flags, overgrown functions. Source: A (Continuous code simplification; Technical debt scanner; Feature flag cleanup), P (Refactor, Code Smell).
1. Scan and list candidates with locations. `single-agent`.
2. Pick a small batch that does not change behavior. `human-in-loop` for anything public.
3. Refactor one candidate at a time with tests green after each. `bounded-loop`. Stop at the first behavior change.
4. Review that behavior is unchanged. `cross-reflection`.

### `test-gaps` Add missing tests
Use when: important logic has thin or no tests. Source: A (Unit-test coverage gap analysis; Risk-based test plan; Spec to Gherkin tests).
1. Rank untested paths by risk to users. `single-agent`.
2. Write tests for the top few. `evaluator-optimizer`. Done when: each test fails if the code is broken on purpose, then passes.
3. Report real bugs found separately; do not change code to fit a test without asking.

### `update-deps` Safe dependency update
Use when: updating packages or tools. Source: A (Safe dependency update with regression loop), L.
1. Baseline: run the full checks before any change. `single-agent`.
2. Vet each update: changelog, breaking changes, security notes. `parallelization` for many packages.
3. Apply safe bumps in small groups, testing after each. `bounded-loop`. Roll back a group that breaks.
4. Report updated, held back and why.

### `speed-up` Make it faster
Use when: slow pages, queries, builds or renders. Source: A (Heavy query sandbox optimizer; Performance regression gate).
1. Measure a baseline the same way each time. `single-agent`.
2. Find the biggest cost by profiling. `react`, bounded.
3. Try candidates in a safe copy. `evaluator-optimizer`, up to 3. Keep only a clear win with the same output.
4. Add a guard check if possible.

## Migrate

### `migrate` Move to a new version, stack or format
Use when: a framework, engine, schema or file format changes. Source: A (Legacy code migration module by module; Safe schema migration pipeline), P (Strangler Fig).
1. Inventory what must move and how to prove it still works. `single-agent`. Done when: a before snapshot or test exists for each part.
2. Plan the order, smallest and least connected first. `one-shot-planning`.
3. **gate** Approve the plan and rollback.
4. Move one part at a time and compare with the snapshot. `bounded-loop` with `evaluator-optimizer`. Done when: outputs match.
5. Remove the old path only after all parts pass.

## Ship

### `release-check` Ready to ship?
Use when: before a release, deploy or publication. Source: A (Release candidate readiness review; Documentation readiness gate; Multi-audience release notes).
1. Gather status in parallel: checks, open bugs, docs, migrations, rollback. `parallelization`.
2. Score each area pass, risk or block with evidence. `self-reflection`.
3. Draft release notes for each audience. `single-agent`.
4. **gate** Ship decision is the user's.

### `docs-update` Bring docs in line
Use when: docs, help text or README lag behind the product. Source: A (Documentation auto-update on PR merge; Doc gap auto-fix from support tickets).
1. Diff what changed against what the docs say. `single-agent`.
2. Draft updates in the project's voice. `single-agent`.
3. Check every claim against the product. `cross-reflection`. Done when: no claim is unverified.

## Research and content

### `research` Research with sources
Use when: a question needs an answer backed by sources. Source: L (Research Summary), P (RAG).
1. Frame the question and what would settle it. `goal-clarification`.
2. Gather sources; split by source when many. `retrieval-augmented-generation` or `parallelization`.
3. Draft the answer with a citation per claim. `single-agent`.
4. Check each claim against its source. `cross-reflection`. Done when: unsupported claims are cut or marked.

### `decide` Compare options and recommend
Use when: choosing between tools, designs, translations, plans. Source: P (Tradeoff), C (debate).
1. Fix the criteria first, weighted by what the user cares about. `goal-clarification`.
2. Assess each option against the same criteria. `parallelization` or `debate`.
3. Recommend one with the main trade-off and what would change the choice. `self-reflection`.

### `source-check` Check text against sources or scans
Use when: citations, OCR, transcriptions or quotes must match originals. Source: pattern catalog worked example, L (Data Cleaning).
1. List every item to check, with a count. `single-agent`.
2. Check a small sample first to confirm the edition, numbering and page mapping. `single-agent`. Done when: the mapping holds for the whole sample.
3. Match each item to its source; split into batches by volume or by count when many, all using the rules from step 2. `retrieval-augmented-generation`, `parallelization`.
4. Confirm doubtful matches on the page image, not OCR alone. `react`, up to 3 looks per item.
5. Reconcile: checked + missing + doubtful = total. `guardrails`. Done when: counts add up with no duplicate or dropped item.

### `data-cleanup` Clean or transform data
Use when: fixing, merging or normalising a dataset. Source: L (Data Cleaning).
1. Profile the data: counts, blanks, duplicates, odd values. `single-agent`.
2. Write rules and run them on a sample. `evaluator-optimizer`. Done when: the sample is right.
3. Run on all data into a new copy; never overwrite the original. `guardrails`.
4. Reconcile counts before and after, with reasons for every dropped row.

### `publication` Build and proof a document
Use when: a booklet, PDF, report layout or print file. Source: P (Feedback Loop).
1. Check sources and the build setup. `single-agent`.
2. Build and render. `single-agent`.
3. Inspect the rendered pages, not just the source: breaks, overflow, fonts, images. `evaluator-optimizer`, bounded. Done when: a page-by-page pass finds nothing.
4. **gate** Show proofs before printing or sending.

### `content-refresh` Update web content
Use when: refreshing pages for accuracy or search. Source: L (SEO Content Refresh; Sitemap Monitoring), A (Weekly product digest).
1. List pages with what is stale, wrong or missing. `single-agent`.
2. Research current facts and search intent. `retrieval-augmented-generation`.
3. Rewrite in the site's voice. `single-agent`, using a writing skill if installed.
4. Check facts, links and metadata. `guardrails`.
5. **gate** Publish.

## Ongoing work

### `resume` Pick up earlier work
Use when: continuing a task from an earlier session or agent.
1. Recover the goal, decisions and last state from notes, history and files. `memory-management`.
2. Compare with the current files and checks; trust the files. `single-agent`.
3. Continue at the first unmet check using that work's workflow. If several efforts are plausible, ask which.

### `onboard` Learn a codebase or project
Use when: first contact with a project, or before a big change. Source: A (Onboarding).
1. Read guidance, structure and entry points. `single-agent`.
2. Trace one real user action end to end. `react`.
3. Write a short map: parts, data flow, how to run and test, sharp edges. Done when: someone could make a small change from it.

### `recurring` Turn repeated work into a loop
Use when: the same job keeps coming back, such as triage, digests or monitoring. Source: L (smallest useful loop; Feedback Improvement Loop), A (Scheduled backlog triage; Automations).
1. Run it once by hand with one source, one goal, one check. `single-agent`.
2. Write the loop: discovery source, check, stop rule, budget, fallback, gate. `one-shot-planning`.
3. Run a few times manually and note what failed. `memory-management`.
4. **gate** Schedule only when reliable, with caps.

### `make-skill` Turn a method into a skill
Use when: the user keeps correcting the same steps. Source: L (Methodology Skill Loop).
1. Collect two or three real examples of the method. `retrieval-augmented-generation`.
2. Write when it applies, the steps and a quality check. `single-agent`.
3. Test on a fresh case with a separate agent. `agent-evaluation`. Done when: it gives the right result without hints.
