---
description: Compact repo map (tree, line counts, symbols) instead of reading files
---

Show a compact map of the project instead of opening files.

Run: `python ~/.gemini/antigravity/skills/thrift/scripts/repomap.py <path> --depth 3` (use `.` if no path was given).
Use the map to decide which files to read, then read only line ranges. Do not open files just to look around.
