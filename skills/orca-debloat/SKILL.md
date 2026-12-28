---
name: orca-debloat
description: Audit and debloat an Orca/agent setup's skills, MCP servers, agents, plugins, hooks and instruction files using its own measured configuration, with approval gates and verification.
metadata:
  opencode/autoinvoke: false
---

# Orca Debloat

Use only when explicitly asked. Reduce recurring context and runtime cost **without removing capabilities the user needs**. This workflow is host-agnostic: discover the current machine's configuration; never copy paths, IDs or decisions from another setup.

## 1. Discover the host

- Identify the OS, home directory, installed agent CLIs, active workspace and configuration locations from the environment.
- Load the host's OpenCode/Orca guidance and version-matched documentation before running configuration commands.
- List installed Orca plugins. Use **Skill Usage** if present; otherwise use native inventories. Do not install anything during the audit.
- Discover starting-context measurement tools through the host's OpenAPI/docs. Examples only: `orca plugin list --json`, `opencode api get /openapi.json`, `claude plugin list`, and `claude plugin details <id>`.
- Map the **actual loading path for every agent/model**: AGENTS.md versus CLAUDE.md fallback, imports, global/project/synced sources and ignored files. Include git-ignored files in discovery; globs may respect `.gitignore`.

## 2. Measure before changing

Create an inventory of skills, MCP servers, agents/subagents, plugins, hooks/mods and always-loaded instruction files. For each entry record:

`kind | id | scope | source/path | always-on tokens | calls/last used | tracked? | confidence | proposed action`

- Separate **listing cost**, **on-invocation body cost**, and **runtime/hook cost**. Never add them together as if identical.
- Deduplicate by loader ID and avoid double-counting plugin totals and their components.
- Record the current starting-context baseline **per agent/model/workspace** when the host exposes one. Prefer provider/tokenizer-reported input and cache usage over characters ÷ 4; label estimates as estimates.
- Note blind spots: nested/synced skills, untracked agents, MCP schema size, hooks, Codex/Gemini coverage, and usage outside the selected period. **No usage data does not mean unused.** Manual-invocation metadata is agent-specific; OpenCode frontmatter does not necessarily hide a skill in Codex, and CLAUDE.md may not be loaded there at all.
- Back up files before editing, outside delivered configuration where possible. Never print secrets or tokens.

## 3. Classify conservatively

- **P0:** broken registrations, stale paths, or duplicates proven duplicate by the actual loader.
- **P1:** high recurring cost with little measured use; test a reversible change after approval.
- **P2:** broad, narrow or occasionally used capabilities; ask whether manual invocation or disablement is preferable.
- **Keep:** active workflows, core tools and entries with inadequate evidence.

## 4. Agree the plan

Present exact IDs, actions, affected agents, estimated savings and capability trade-offs. Ask before disabling, uninstalling or deleting. Use reversible disables by default; require explicit confirmation for uninstalls, deletion or edits to user-authored work.

## 5. Apply safely

- Prefer native CLI/loader controls. Do not edit sync-managed skill files directly; use permissions, native overrides or sync-source controls.
- Preserve unrelated settings and existing user preferences. Use structured, atomic edits and detect concurrent file changes.
- Disable MCP servers while preserving configuration where supported; report per-project and future-project limitations.
- Preserve automatic discovery by default. Compare shorter descriptions and name-only listings where supported. Manual-only loses automatic selection and requires approval. Verify the model-visible prompt for each agent: Codex uses `agents/openai.yaml` with `policy.allow_implicit_invocation: false` for explicit-only skills.
- Condense instruction files only with this sequence: **backup → behavioral inventory → scratch candidate → independent original-vs-candidate review → restore nuance → re-review → apply**. Move reference tables to on-demand files and verify their rows/links remain identical.
- Treat content review and cost review as **independent gates**. Never merge instruction files or move rules without modeling each agent's loader; revert a candidate that grows any required loading path. Enumerate every on-demand read trigger, including commit-only and activation/shelving cases.
- Check tracked/ignored/dirty state and original hashes immediately before replacement. If savings are negligible, keep the original.
- Follow repository commit rules after instruction/index changes.

## 6. Verify

- Parse edited configuration and check native plugin/MCP/skill status.
- Confirm required tools still connect and intended skills remain registered or disabled as requested.
- Verify moved content, paths, commands and project rows against the original.
- Run relevant tests and commit when required.
- Measure a **fresh** session per affected agent/model if possible; existing prompts do not shrink retroactively. Label unmeasured savings as estimates.

## 7. Optimize new session contexts per model

- Start **control and candidate sessions** with the same workspace, agent, initial prompt and configuration; change one variable at a time. Existing prompts cannot measure the improvement.
- Record model/provider/variant, context limit, actual input and cache tokens, and the system-prompt breakdown: instructions, skills, tools, MCP and messages.
- Tune for the model's context window, tokenizer, tool schemas, cache behavior and reasoning needs. A large context window does not make recurring input or cache reads free.
- Compare task quality and required behavior as well as size; the smallest context is not automatically the best.
- Report before/after results **per model**, keep the control for comparison, and do not generalize one model's optimum to another.

### Check the comparison

- Separate resident context from deferred schemas, reserved buffers and conversation history. Never count deferred tokens as startup savings. Compare like metrics within one provider. Cached input may already be included in total input.
- For MCP, measure instructions separately from tool schemas. Isolate one server at a time in a temporary profile. Check discovery and a harmless read, without changing live connections.
- Test each changed skill with the same explicit invocation and an ordinary request that omits its name. Use safe fixtures. Record selection and outcome separately. A registered command alone proves neither. Revert unexpected regressions if the edited state is unchanged.
- If a run fails or the resolved model changes, mark the comparison inconclusive. Keep estimates separate from measured deltas.

## 8. Report

List changed IDs and actions, measured/estimated savings, backup locations, verification results, blind spots, re-enable steps and remaining recommendations. Never claim that an untracked item was proven unused.

## Hard rules

- No hardcoded paths, plugin IDs or skill choices from another machine.
- No unapproved installation, deletion or capability removal.
- No secret exposure, sync-file editing, double-counting or unverified “unused” claims.
- Preserve behavior and user work; shorter is not success if meaning changed.
