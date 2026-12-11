#!/usr/bin/env python3
"""Trim noisy stdin: keep head, tail, and error-like lines; collapse repeats."""
import argparse
import re
import sys

PAT = re.compile(r"error|fail|exception|traceback|panic|fatal|warning|assert|denied", re.I)


def trim(lines, head=20, tail=20, maxerr=40):
    # collapse consecutive duplicates
    out = []
    for ln in lines:
        if out and out[-1][0] == ln:
            out[-1][1] += 1
        else:
            out.append([ln, 1])
    lines = [f"{l} (x{c})" if c > 1 else l for l, c in out]
    if len(lines) <= head + tail + maxerr:
        return lines
    keep = set(range(head)) | set(range(len(lines) - tail, len(lines)))
    errs = [i for i, l in enumerate(lines) if i not in keep and PAT.search(l)]
    keep |= set(errs[:maxerr])
    res, prev = [], -1
    for i in sorted(keep):
        if i != prev + 1:
            res.append(f"... [{i - prev - 1} lines omitted] ...")
        res.append(lines[i])
        prev = i
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", "--head", type=int, default=20)
    ap.add_argument("-t", "--tail", type=int, default=20)
    ap.add_argument("-e", "--maxerr", type=int, default=40)
    a = ap.parse_args()
    lines = sys.stdin.read().splitlines()
    print("\n".join(trim(lines, a.head, a.tail, a.maxerr)))


if __name__ == "__main__":
    main()
