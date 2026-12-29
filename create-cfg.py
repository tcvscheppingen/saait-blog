#!/usr/bin/env python3
"""Create Saait .cfg files from Markdown frontmatter."""

import argparse
from datetime import date, datetime
from pathlib import Path
import sys

import yaml


def config_value(value):
    """Convert a value to a single-line Saait config value."""
    if isinstance(value, (date, datetime)):
        return value.isoformat()[:10]
    if value is None:
        return ""
    return " ".join(str(value).split())


def process_file(md_path, remove_frontmatter=False):
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)

    if not lines or lines[0].strip() != "---":
        raise ValueError("file does not start with YAML frontmatter")

    closing_index = next(
        (i for i in range(1, len(lines)) if lines[i].strip() == "---"),
        None,
    )
    if closing_index is None:
        raise ValueError("frontmatter has no closing ---")

    metadata = yaml.safe_load("".join(lines[1:closing_index])) or {}
    if not isinstance(metadata, dict):
        raise ValueError("frontmatter must contain YAML key/value fields")

    pub_date = metadata.get("pubDate")
    updated_date = metadata.get("updatedDate") or pub_date or date.today()

    fields = [
        f"filename = {md_path.stem}.html",
        f"title = {config_value(metadata.get('title', md_path.stem))}",
        f"description = {config_value(metadata.get('description', ''))}",
    ]

    if pub_date is not None:
        fields.append(f"created = {config_value(pub_date)}")

    fields.append(f"updated = {config_value(updated_date)}")

    cfg_path = md_path.with_suffix(".cfg")
    cfg_path.write_text("\n".join(fields) + "\n", encoding="utf-8")

    if remove_frontmatter:
        body = "".join(lines[closing_index + 1:])
        if body.startswith("\r\n"):
            body = body[2:]
        elif body.startswith("\n"):
            body = body[1:]
        md_path.write_text(body, encoding="utf-8")

    print(f"Wrote {cfg_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--remove-frontmatter",
        action="store_true",
        help="remove the frontmatter from each Markdown file after making its config",
    )
    parser.add_argument("files", nargs="+", type=Path, help="Markdown files to process")
    args = parser.parse_args()

    failed = False
    for md_path in args.files:
        try:
            process_file(md_path, args.remove_frontmatter)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            print(f"{md_path}: {exc}", file=sys.stderr)
            failed = True

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

