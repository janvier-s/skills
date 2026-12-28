---
name: agent-md-condense
description: Condense AGENTS.md, CLAUDE.md and other agent instructions for model efficiency, then independently review against the original and restore lost nuance.
metadata:
  opencode/autoinvoke: false
---

# Agent MD Condense

Use only when explicitly asked. Optimize instruction files for **agent retrieval and execution**, not human prose.

## Workflow

1. **Back up and measure.** Copy the original to scratch. Record bytes, lines and estimated tokens (characters ÷ 4, labelled as an estimate). Read the entire original and follow the host repository's access rules.
2. **Inventory behavior.** List every rule, path, ID, command, threshold, priority, exception, negation and caveat. Mark content that is always loaded versus reference material that can move to an on-demand file.
3. **Draft in scratch.** Never edit the original yet. Remove duplication and human-oriented explanation. Use dense, imperative, unambiguous language. Move tables and details to pointed-to files when that reduces every-session cost.
4. **Review independently.** Give a fresh reviewer/subagent the original, candidate and inventory - not your summary. Require two passes: omitted/changed meaning, then ambiguity or execution failures. Every issue must quote the original and identify the candidate location and severity.
5. **Restore and repeat.** Reinsert lost nuance and fix broken paths, commands, IDs, scope and precedence. Re-review until no high/medium issues remain; report any residual low-risk trade-offs.
6. **Apply and report.** Only then replace the original, preserving the backup. Verify links and required repository checks/commits. Report old/new estimates, moved content, restored nuances, unresolved issues and backup path.

## Loader and cost gates

- Map the **actual loading path for each agent/model**: AGENTS.md versus CLAUDE.md fallback, imports, global/project/synced sources and ignored files. Price each path separately before merging or moving content.
- Content review and cost review are **independent gates**. A candidate can preserve meaning yet increase one agent's context; reject and revert it.
- When moving rules on-demand, enumerate every read trigger - including activation/shelving, scratch creation, records and commit-only requests - so the rules remain discoverable.
- Discovery must include git-ignored files; a glob may respect `.gitignore`. Check tracked/ignored/dirty state and original hashes immediately before replacement.
- If measured savings are negligible, keep the original rather than risk nuance.
- Measure a fresh session per agent/model when possible. Characters ÷ 4 is only an estimate, not a tokenizer measurement.

## Test behavior before applying

- For each moved or rewritten rule, record a sample request, expected files read, action and forbidden action. Include a near miss where the rule must stay inactive.
- Trace each case from the actual entry point with only automatically loaded instructions visible. Follow references only when triggered. Compare the original and candidate decisions without executing side effects.
- Check every referenced path from the project root and a nested working directory. Reject circular imports, missing triggers and references that require knowing the hidden rule first.
- Compare startup cost and cost after a typical lookup separately. If a reference is imported automatically, include it at startup.

## Non-negotiables

- Never delete constraints merely to save tokens.
- Preserve negations, exceptions, thresholds, IDs, paths, commands and caveats exactly in meaning.
- Do not invent rules or silently broaden/narrow scope.
- Abbreviate only when unambiguous to the executing agent.
- A shorter file is not success if behavior changed.
