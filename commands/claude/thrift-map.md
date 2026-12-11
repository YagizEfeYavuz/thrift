---
description: Compact repo map (tree, line counts, symbols) instead of reading files
argument-hint: [path]
allowed-tools: Bash(python:*)
---

Show a compact map of the project instead of opening files.

Run: `python ~/.claude/skills/thrift/scripts/repomap.py $ARGUMENTS --depth 3` (use `.` if no path was given).
Use the map to decide which files to read, then read only line ranges. Do not open files just to look around.
