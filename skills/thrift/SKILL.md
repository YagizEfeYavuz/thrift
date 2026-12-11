---
name: thrift
description: Cut token usage while working. Use on any coding task, especially large repos, long logs, test/build output, or long sessions. Rules for reading less, printing less, answering tersely, and keeping context small.
---

# thrift: spend fewer tokens

Apply these by default. Never trade correctness for brevity: if a shortcut risks a wrong answer, read more.

## 1. Read less
- Search before opening: `grep -rn`, `rg`, or `scripts/repomap.py .` to locate code.
- Read line ranges, not whole files. Check size first (`wc -l`).
- Never re-read a file already in context unless it changed.
- Skip generated/vendor dirs: node_modules, dist, build, .git, lockfiles, minified files.

## 2. Print less
- Pipe noisy commands through the filter: `cmd 2>&1 | python scripts/trim.py`
  (keeps head, tail, and error/fail lines; collapses repeated lines).
- Prefer quiet flags (`-q`, `--quiet`, `--short`, `--oneline`, `git diff --stat` first).
- Run only the relevant test (`-k name`, single file), not the whole suite, until the final check.
- On failure, report the key error lines, not the log.

## 3. Write less
- Lead with the answer or result. No restating the task, no recap of what the diff shows.
- Make targeted edits; never rewrite a whole file to change a few lines.
- No filler, no repeated plans, no option lists you will not pursue.
- One short summary at the end: what changed, what was verified, what remains.

## 4. Delegate carefully
- Use a subagent only for wide searches; ask for conclusions with file:line refs, never file dumps.
- Do not spawn agents for a handful of tool calls.

## 5. Keep context small
- At a task boundary, suggest compacting or a fresh session instead of carrying dead context.
- For long work keep a few lines in `NOTES.md` (decisions, next step) so context can be dropped safely.
- Drop big tool results from your reasoning once you have extracted what you need.

## Helpers (optional, stdlib Python)
- `scripts/trim.py [-n 20] [-t 20]`: filter stdin.
- `scripts/repomap.py [path] [--depth 3]`: compact tree with sizes and top-level symbols.
- `scripts/tokcount.py [files...]`: rough token estimate (chars/4); reads stdin if no files.
