# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown>=3.6"]
# ///
"""Render the root README.md into a standalone HTML page."""

from __future__ import annotations

import argparse
import html
import re
import shutil
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def build(source: Path, out_dir: Path) -> Path:
    text = source.read_text(encoding="utf-8")

    match = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
    title = match.group(1).strip() if match else "Matthieu Sarter"
    plain_title = re.sub(r"[^\w\s,'’.-]", "", title).strip()

    desc_match = re.search(r"^(?!#|\s*$|[-*\[!]).+$", text, flags=re.MULTILINE)
    description = desc_match.group(0).strip() if desc_match else plain_title

    body = markdown.markdown(
        text, extensions=["extra", "sane_lists", "smarty"], output_format="html"
    )

    template = (HERE / "template.html").read_text(encoding="utf-8")
    page = (
        template.replace("{{ title }}", html.escape(plain_title))
        .replace("{{ description }}", html.escape(description))
        .replace("{{ content }}", body)
    )

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    shutil.copy(HERE / "style.css", out_dir / "style.css")
    shutil.copytree(HERE / "themes", out_dir / "themes")
    return out_dir / "index.html"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "README.md")
    parser.add_argument("--out", type=Path, default=HERE / "dist")
    args = parser.parse_args()
    print(f"Built {build(args.source, args.out)}")


if __name__ == "__main__":
    main()
