#!/usr/bin/env python3
"""Rough token estimate (chars/4) for files or stdin."""
import sys


def est(text):
    return (len(text) + 3) // 4


if __name__ == "__main__":
    if len(sys.argv) > 1:
        total = 0
        for p in sys.argv[1:]:
            n = est(open(p, errors="replace").read())
            total += n
            print(f"{n:>8}  {p}")
        print(f"{total:>8}  total")
    else:
        print(est(sys.stdin.read()))
