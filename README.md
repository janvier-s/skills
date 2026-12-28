# Agent skills

Eight independent skills for agent workflows, GitHub issues and visual review. Install only the ones you need.

| Skill | What it does | Requirements |
| --- | --- | --- |
| [agent-md-condense](skills/agent-md-condense/SKILL.md) | Shorten agent instructions and check that constraints and exceptions survive. | Independent reviewer for the final comparison |
| [orca-debloat](skills/orca-debloat/SKILL.md) | Measure context overhead and propose reversible changes for approval. | Orca or a local agent setup |
| [pattern](skills/pattern/SKILL.md) | Choose a workflow from a [catalog of agent patterns](skills/pattern/references/catalog.md) and explain trade-offs. | No extra tools |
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

## Try it

- “Use agent-md-condense to draft a shorter AGENTS.md and check every exception.”
- “Use orca-debloat to measure overhead. Show the plan before changing anything.”
- “Use pattern to recommend a workflow for reviewing a long manuscript.”
- “Use handoff to continue this task in a fresh Orca session.”
- “Use issue to see whether anyone has reported this crash. Only search.”
- “Use issue-orca to file this bug if there is no matching report.”
- “Use crop-collage to show every occurrence of ‘prayer’ on these scans.”
- “Use translate-images to make a French version of these slides, retaining the illustrations.”

The image scripts support [uv](https://docs.astral.sh/uv/) for automatic Python dependency setup. Install [Tesseract](https://tesseract-ocr.github.io/tessdoc/Installation.html) separately with the source language pack. OCR and rendering run locally. Your agent may send text or image previews to its model provider.

![Two English originals alongside their French translations](skills/translate-images/example.jpg)

The issue skills use [GitHub CLI](https://cli.github.com/). Screenshot uploads also need a signed-in browser. Check the target repository and remove private information before publishing.

## Maintaining the collection

The maintainer edits the installed skills and runs `python3 export.py` to refresh the listed files. Review the diff before committing. Installation does not require the export script.
