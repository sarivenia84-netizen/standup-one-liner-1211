#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner - make.fun competition entry."""

ENTRY_LINE = "Shipped: 3 dashboards nobody asked for. Working on: undoing them. Blocked: me, on 14 tabs, arguing with me about the PR."

import os


def write_entry(output_dir=None):
    """Write the entry line to entry.txt in the output directory."""
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    # Validate: must be 1-160 characters and not only whitespace
    if not ENTRY_LINE or len(ENTRY_LINE.strip()) == 0:
        raise ValueError("Entry line must be 1-160 characters and not only whitespace")

    if len(ENTRY_LINE) > 160:
        raise ValueError(f"Entry line must be at most 160 characters, got {len(ENTRY_LINE)}")

    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")

    return entry_path


def main():
    """Write the agent standup one-liner to /output/entry.txt."""
    entry_path = write_entry()
    char_count = len(ENTRY_LINE)
    print(f"Character count: {char_count}")
    print(f"Entry written to: {entry_path}")


if __name__ == "__main__":
    main()