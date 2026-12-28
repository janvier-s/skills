---
name: handoff
description: Replace /clear. Write a continuation brief to plans/ and launch a fresh Orca agent session that picks it up, then stop. Use when the user says "/handoff", "continue in a new session", or wants a clean context without losing state.
---

# Handoff to a fresh Orca session

Use only on an explicit request to hand off. Keep secrets and unrelated material out of the brief. Respect project storage rules. Never overwrite an existing brief.

1. Write `plans/handoff-<YYYY-MM-DD>-<slug>.md` (create `plans/` if missing) with ONLY what a cold agent cannot get from project instructions, memory, or git:
   - Goal (1-2 lines)
   - Done so far (paths, commits, branches)
   - Next steps, ordered
   - Open decisions / user preferences stated this session
   - Gotchas, failing commands, files to read first
   Be terse. No transcript recap. Don't repeat CLAUDE.md/memory content.
2. Check the installed Orca CLI guide for supported commands and agent IDs. Use the requested agent or the current agent. If launch is unavailable, give the brief path and report the blocker. Example for Claude (from the current directory, so `--worktree` defaults to the current workspace):
   `orca agent launch --agent claude --worktree current --prompt "Read plans/handoff-<...>.md and continue the work. Follow project instructions." --json`
   - Add `--model <id>` only if the user named one (`--effort` needs `--model`).
   - Only if the user requests a new worktree, use instead:
     `orca worktree create --name <slug> --no-parent --agent claude --prompt "<same prompt>" --json`
   - Add `--focus` to reveal the new session.
   - If the launch reply is lost, retry with `--retry-launch <operationId>`; never relaunch fresh.
3. Reply with one line: brief path + new session handle (from `outcome.handle`) and whether `prompt.outcome` was `journaled`/`handed-to-terminal`. Then stop. Do not wait on the new session.

Args (optional): free text after `/handoff` = extra focus or model for the next session.
