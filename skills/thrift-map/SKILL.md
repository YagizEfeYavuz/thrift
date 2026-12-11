---
name: thrift-map
description: Print a compact repo map (tree, line counts, top-level symbols) instead of opening files. Use when orienting in an unfamiliar project, or when the user types /thrift-map [path].
---

# thrift-map

Run the helper from the sibling `thrift` skill folder (`thrift/scripts/repomap.py`):

`python <skills-dir>/thrift/scripts/repomap.py <path or .> --depth 3`

Use the map to pick files, then read only line ranges. Do not open files just to look around.
