#!/usr/bin/env python3
"""Compact repo map: tree with line counts and top-level symbols."""
import argparse
import os
import re

SKIP = {".git", "node_modules", "dist", "build", "__pycache__", ".venv", "venv", ".next", "target"}
SYM = re.compile(r"^(?:export\s+)?(?:async\s+)?(?:def|class|function|func|fn|struct|interface)\s+(\w+)")


def symbols(path, limit=8):
    try:
        with open(path, errors="replace") as f:
            found = [m.group(1) for l in f if (m := SYM.match(l))]
    except OSError:
        return []
    return found[:limit]


def walk(root, depth, maxdepth, prefix=""):
    try:
        names = sorted(os.listdir(root))
    except OSError:
        return
    for n in names:
        if n in SKIP or n.startswith(".") and n != ".github":
            continue
        p = os.path.join(root, n)
        if os.path.isdir(p):
            print(f"{prefix}{n}/")
            if depth < maxdepth:
                walk(p, depth + 1, maxdepth, prefix + "  ")
        else:
            try:
                with open(p, "rb") as f:
                    lines = sum(1 for _ in f)
            except OSError:
                continue
            s = symbols(p)
            print(f"{prefix}{n} ({lines}L)" + (f" [{', '.join(s)}]" if s else ""))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--depth", type=int, default=3)
    a = ap.parse_args()
    walk(a.path, 1, a.depth)
