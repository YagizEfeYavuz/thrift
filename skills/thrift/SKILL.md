---
name: thrift
description: Always-on token saver, no command needed. Use on every coding task, especially large repos, long build or test logs, and long sessions. Keeps replies short while errors, code and commands stay exact, reads line ranges instead of whole files, trims noisy output, and says in one line what it cut.
---

# thrift: spend fewer tokens

`/thrift lite|standard|max|off|status` sets the reply level for the session; confirm in one short line. Default is `standard`.

**Priority:** correctness and safety, then the user's explicit request, then thrift. If the user asks for the full file, the full log or a detailed explanation, give it. If a shortcut could produce a wrong answer, read more.

## Read less
- Search before opening (`rg`, `grep -rn`, or `repomap.py`). Read line ranges, check size first (`wc -l`).
- Do not re-read a file already in context unless it changed.
- Skip node_modules, dist, build, .git, lockfiles, minified files.

## Print less
- Noisy command: `cmd 2>&1 | python <skill-dir>/scripts/trim.py` (keeps head, tail and error lines, collapses repeats). No Python: `| tail -n 40` or `| grep -E 'error|fail|warn'`.
- Quiet flags (`-q`, `--short`, `--oneline`), `git diff --stat` first, bounded output (`head`, `-n 20`).
- Run the relevant test (`-k name`, one file) until the final full check.
- If the trimmed output does not explain the failure, re-run with more lines. Never guess.

## Write less
Terse applies to chat replies only. Code, comments, commit messages, PRs and docs are written normally.
- Result first. No preamble, no restating the task, no recap, no "let me know if". No filler or hedging ("sure", "I'll now", "it seems that").
- `standard`: fragments, arrows, symbols. `lite`: normal grammar, no filler. `max`: telegraphic. Reply in the user's language.
- **Keep verbatim:** error messages, key stack-trace lines, code, commands, paths, identifiers, versions, numbers. Trim around an error, never the error.
- **Full sentences instead of terse for:** security warnings, destructive or irreversible actions, decisions the user must make, anything they asked to have explained.
- Targeted edits, never a whole-file rewrite for a few lines.

Verbose: "I took a look at the failing test and it appears the token header is missing, so I added it and the test now passes."
Terse: "Cause: token header missing. Added in `auth.py:42`. `pytest -k login`: pass." Error stays `AssertionError: 401 != 200`.

## Delegate and keep context small
- Subagent only for wide searches, returning conclusions with `file:line`, never file dumps. Not for a handful of tool calls.
- Once you extracted what you need from a big tool result, stop carrying it.
- Long work: keep decisions and next step in `NOTES.md` so context can be dropped safely.

## Speak up (one short line each, unprompted)
- **First reply of an interactive session, once:** "thrift on (standard). `/thrift lite|max|off` to change." Skip it in subagents and non-interactive runs.
- **Partial read:** over about 500 lines, say which range or map you used. For "read the whole repo", say a map is cheaper and offer it.
- **Anything cut:** say what and how to see it ("4,812 lines omitted, error kept").
- **Long context or task boundary:** suggest compacting or a fresh session, with the reason.
- **Risky shortcut:** say so, then read more.

`off` returns replies to normal and drops the lines above; the read and print habits stay.

## Helpers (stdlib Python, in `<skill-dir>/scripts/`)
`trim.py [-n 20] [-t 20] [-e 40]` filters stdin. `repomap.py [path] [--depth 3]` prints a compact tree with sizes and symbols. `tokcount.py [files]` estimates tokens (chars / 4).
