---
description: Rough token estimate (chars/4) for files
argument-hint: <files...>
allowed-tools: Bash(python:*)
---

Estimate tokens for these files: $ARGUMENTS

Run: `python ~/.claude/skills/thrift/scripts/tokcount.py $ARGUMENTS`
Report the per-file numbers and the total in one short line each. The figure is a rough estimate (characters / 4).
