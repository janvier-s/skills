"""Refresh the public collection from selected installed skill files."""
from pathlib import Path
from shutil import copyfile

source = Path.home() / ".agents" / "skills"
output = Path(__file__).resolve().parent / "skills"
files = {
    "agent-md-condense": ["agents/openai.yaml"],
    "orca-debloat": ["agents/openai.yaml"],
    "state-machine-audit": [],
    "pattern": ["references/catalog.md"],
    "workflow": ["agents/openai.yaml", "references/workflows.md"],
    "handoff": ["agents/openai.yaml"],
    "issue": [],
    "issue-orca": [],
    "crop-collage": ["agents/openai.yaml", "scripts/collage.py"],
    "translate-images": ["agents/openai.yaml", "scripts/images.py", "example.jpg",
                         "references/slides.md", "scripts/ocr.swift", "scripts/render.swift"],
}

for name, extras in files.items():
    for item in ["SKILL.md", *extras]:
        src = source / name / item
        dst = output / name / item
        if not src.is_file() or src.resolve() != src or dst.is_symlink():
            raise ValueError(f"Expected regular files for {name}/{item}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix == ".md":
            text = src.read_text(encoding="utf8")
            # Keep explicit invocation in the workflow and agents/openai.yaml.
            if item == "SKILL.md" and "agents/openai.yaml" in extras:
                text = text.replace("disable-model-invocation: true\n", "")
            text = text.replace(" " + chr(0x2014) + " ", " - ").replace(chr(0x2014), " - ")
            dst.write_text(text, encoding="utf8")
        else:
            copyfile(src, dst)
