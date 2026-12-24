#!/usr/bin/env python3
"""Bring the labels of repositories in line with labels.toml. Creates and corrects, never deletes.

  sync_labels.py owner/name ...                             show what would change
  sync_labels.py --apply owner/name ...                     change it
  sync_labels.py --without "needs: Gunnar" owner/name ...   leave a label out
"""
import argparse
import json
import subprocess
import tomllib
from pathlib import Path
from urllib.parse import quote

LABELS = tomllib.loads((Path(__file__).parent / "labels.toml").read_text())["label"]


def changes(wanted, existing):
    """What to do, as (action, current name, label). GitHub compares label names without case."""
    by_name = {label["name"].lower(): label for label in existing}
    for label in wanted:
        current = by_name.get(label["name"].lower())
        if current is None:
            yield "create", None, label
        elif (current["name"], current["color"].lower(), current["description"] or "") != (
                label["name"], label["color"].lower(), label["description"]):
            yield "correct", current["name"], label


def gh(*args):
    return subprocess.run(["gh", "api", *args], check=True, capture_output=True, text=True).stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--apply", action="store_true", help="change the labels instead of only showing the changes")
    parser.add_argument("--without", action="append", default=[], metavar="LABEL", help="leave this label out")
    parser.add_argument("repositories", nargs="+", metavar="owner/name")
    args = parser.parse_args()
    if unknown := set(args.without) - {label["name"] for label in LABELS}:
        parser.error(f"not in labels.toml: {', '.join(sorted(unknown))}")
    wanted = [label for label in LABELS if label["name"] not in args.without]
    for repository in args.repositories:
        pages = json.loads(gh("--paginate", "--slurp", f"repos/{repository}/labels?per_page=100"))
        for action, current, label in changes(wanted, [entry for page in pages for entry in page]):
            print(f"{repository}: {action} {label['name']}")
            if not args.apply:
                continue
            fields = ["-f", f"color={label['color']}", "-f", f"description={label['description']}"]
            if action == "create":
                gh(f"repos/{repository}/labels", "-f", f"name={label['name']}", *fields)
            else:
                gh("-X", "PATCH", f"repos/{repository}/labels/{quote(current, safe='')}",
                   "-f", f"new_name={label['name']}", *fields)


if __name__ == "__main__":
    main()
