# Agent skills

Ten independent skills for agent workflows, code audits, GitHub issues and visual review. Install only the ones you need.

| Skill | What it does | Requirements |
| --- | --- | --- |
| [agent-md-condense](skills/agent-md-condense/SKILL.md) | Shorten agent instructions and check that constraints and exceptions survive. | Independent reviewer for the final comparison |
| [orca-debloat](skills/orca-debloat/SKILL.md) | Measure context overhead and propose reversible changes for approval. | Orca or a local agent setup |
| [pattern](skills/pattern/SKILL.md) | Choose an agent pattern from a [catalog](skills/pattern/references/catalog.md), draft a brief, run it, or launch it in another agent. | Optional Orca for launching |
| [workflow](skills/workflow/SKILL.md) | Pick a named multi-step route from a [catalog of 30 workflows](skills/workflow/references/workflows.md), where each step uses its own pattern. | Optional `pattern` skill and Orca for launching |
| [state-machine-audit](skills/state-machine-audit/SKILL.md) | Map an app's state machines, confirm bugs and races, and fix them test-first. | A project you can run and test |
| [handoff](skills/handoff/SKILL.md) | Write a continuation brief and start a fresh session on request. | Orca for session launch |
| [issue](skills/issue/SKILL.md) | Search open and closed issues in the current repository and file a new one when requested. | Authenticated GitHub CLI |
| [issue-orca](skills/issue-orca/SKILL.md) | Search or file issues specifically in [stablyai/orca](https://github.com/stablyai/orca). | Authenticated GitHub CLI |
| [crop-collage](skills/crop-collage/SKILL.md) | Pack selected words or image regions into numbered sheets for visual review. | Python 3.10+ and Pillow, optional Tesseract |
| [translate-images](skills/translate-images/SKILL.md) | Extract image text, translate it with your agent and render new PNGs. Includes a [macOS slide template](skills/translate-images/references/slides.md). | Python 3.10+, Pillow and Tesseract, or Swift on macOS for the slide template |

## Install

With the [skills CLI](https://github.com/vercel-labs/skills), select skills and agents interactively.

```sh
npx skills add janvier-s/skills
```

To install one skill globally, for example for Claude Code and Codex, run

```sh
npx skills add janvier-s/skills --skill crop-collage -g -a claude-code -a codex
```

For manual installation, copy a complete folder from [skills](skills) into your agent’s skills directory. Keep SKILL.md and its sibling folders together. Restart the agent if needed.

## Usage examples

Copy a prompt into your agent after installation. Replace the sample paths and tasks with your own.

### agent-md-condense

```text
Use agent-md-condense to shorten AGENTS.md. Show the draft and flag any rules that changed meaning.
```

### orca-debloat

```text
Use orca-debloat to measure how much context my Orca setup uses at startup. Suggest three changes and wait for approval.
```

### pattern

```text
Use pattern to recommend an agent pattern for checking 200 citations. Explain how to handle uncertain matches.
```

### workflow

```text
Use workflow to pick a multi-step plan for fixing a flaky checkout test, with a pattern and check for each step.
```

### state-machine-audit

```text
Use state-machine-audit on the checkout flow. Report confirmed bugs before fixing anything.
```

### handoff

```text
Use handoff to continue this debugging session in a fresh Orca session. Start with the failing login test.
```

### issue

```text
Use issue to search open and closed issues for crashes when exporting a PDF. Only report matches.
```

### issue-orca

```text
Use issue-orca to check whether Orca losing pinned tabs after restart is already reported. If not, file a bug with my attached steps.
```

### crop-collage

```text
Use crop-collage to find “prayer” in the English scans in ./scans and show the matches on numbered sheets.
```

### translate-images

```text
Use translate-images to translate the posters in ./originals into French. Keep the artwork and save the PNGs in ./French.
```

## Setup and privacy

The image scripts support [uv](https://docs.astral.sh/uv/) for automatic Python dependency setup. Install [Tesseract](https://tesseract-ocr.github.io/tessdoc/Installation.html) separately with the source language pack. OCR and rendering run locally. Your agent may send text or image previews to its model provider.

![Two English originals alongside their French translations](skills/translate-images/example.jpg)

The issue skills use [GitHub CLI](https://cli.github.com/). Screenshot uploads also need a signed-in browser. Check the target repository and remove private information before publishing.

## Maintaining the collection

The maintainer edits the installed skills and runs `python3 export.py` to refresh the listed files. Review the diff before committing. Installation does not require the export script.
