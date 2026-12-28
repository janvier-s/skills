"""Refresh the public collection from selected installed skill files."""
from pathlib import Path
from shutil import copyfile

source = Path.home() / ".agents" / "skills"
output = Path(__file__).resolve().parent / "skills"
files = {
    "issue": [],
    "issue-orca": [],
    "crop-collage": ["agents/openai.yaml", "scripts/collage.py"],
    "translate-images": ["agents/openai.yaml", "scripts/images.py", "example.jpg"],
}

for name, extras in files.items():
    for item in ["SKILL.md", *extras]:
        src = source / name / item
        dst = output / name / item
        if not src.is_file() or src.resolve() != src or dst.is_symlink():
            raise ValueError(f"Expected regular files for {name}/{item}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        copyfile(src, dst)
