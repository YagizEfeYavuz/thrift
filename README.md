# thrift

[![npm](https://img.shields.io/npm/v/@yagizefeyavuz/thrift?color=2f5bea)](https://www.npmjs.com/package/@yagizefeyavuz/thrift)
[![license](https://img.shields.io/github/license/YagizEfeYavuz/thrift?color=1f7a4d)](LICENSE)
[![tests](https://github.com/YagizEfeYavuz/thrift/actions/workflows/test.yml/badge.svg)](https://github.com/YagizEfeYavuz/thrift/actions)
[![site](https://img.shields.io/badge/site-live-1c1b17)](https://yagizefeyavuz.github.io/thrift/)

An agent skill that makes AI coding agents (Claude Code, Antigravity, Codex, Gemini CLI, anything that reads `SKILL.md` or `AGENTS.md`) spend fewer tokens. It stays on by itself: no command needed.

## See the difference

Two simulated Claude Code sessions run the same job, fixing a failing login test. The left one reads the whole file and swallows the full test log. The right one has thrift loaded.

<p align="center"><img src="docs/demo-compare.gif" alt="Simulated Claude Code session, without thrift versus with thrift: about 52,200 versus 878 tokens of context" width="900"></p>
<p align="center"><sub>Simulated session on synthetic data (a 1,200-line file and a 5,001-line log), tokens estimated as characters / 4. Regenerate with <code>python tools/make_demo_gif.py</code>.</sub></p>

The difference is not magic. The agent on the right searched before it read, read 31 lines instead of 1,200, ran only the relevant test through `trim.py` so the error line survived and the other 4,812 lines did not, and answered in one line. Each of those habits is a rule in the skill. The numbers are specific to this synthetic example: on a real project they will differ, and they are not a promise.

## Two ways to install it

With npm you can run the installer once with `npx`, or install the `thrift` command globally.

<p align="center"><img src="docs/demo-install.gif" alt="Installing thrift with npx and globally with npm" width="760"></p>
<p align="center"><sub>Simulated terminal. The paths are the ones the installer really writes. Regenerate with <code>python tools/make_extra_gifs.py</code>.</sub></p>

| | `npx` (run once) | Global (`npm i -g`) |
|---|---|---|
| Command | `npx @yagizefeyavuz/thrift@latest --claude` | `npm i -g @yagizefeyavuz/thrift` then `thrift --claude` |
| What stays on your machine | Only the installed skill files | The `thrift` command, plus the skill files |
| Updating | Run it again with `@latest` | `npm update -g @yagizefeyavuz/thrift`, then run `thrift --<agent>` again |
| Best for | One agent, one machine, trying it out | Several agents or machines |

Either way the installer only copies files: the skill folders, plus the command files for Codex and Gemini CLI. It runs nothing in the background. The skill is Markdown and three small Python scripts, so you can read all of it before you install. Python 3 is needed for the helpers, Node.js 18 or newer for `npx`.

No Node? Clone the repo and run `./install.sh --claude` (same flags).

## Install for your agent

```bash
npx @yagizefeyavuz/thrift --claude       # Claude Code
npx @yagizefeyavuz/thrift --antigravity  # Antigravity (App, CLI, IDE)
npx @yagizefeyavuz/thrift --codex        # Codex
npx @yagizefeyavuz/thrift --gemini       # Gemini CLI custom commands
npx @yagizefeyavuz/thrift --project      # Antigravity workspace skills (./.agents/skills)
npx @yagizefeyavuz/thrift --agents-md    # any agent that reads AGENTS.md
```
`--codex-prompts` also installs the legacy Codex prompts. After installing, start a new session so the agent loads the skill.

### How each agent loads it

| Agent | Skill location | Slash commands | Notes |
|---|---|---|---|
| **Claude Code** | `~/.claude/skills/<name>/SKILL.md` | A skill is also a command: `/thrift`, `/thrift-map`, `/thrift-count`. Old `commands/*.md` files still work | Skills are the recommended format, commands were merged into them |
| **Codex** (OpenAI) | `~/.agents/skills/` (user), `.agents/skills/` (repo) | Skills are invoked explicitly or implicitly. Custom prompts (`~/.codex/prompts/*.md`, `/prompts:thrift`) are **deprecated** | Persistent rules: `~/.codex/AGENTS.md` |
| **Antigravity** | `~/.gemini/config/skills/` (global), `.agents/skills/` (workspace; legacy `.agent/skills` still read) | In the CLI every skill becomes a slash command; the App accepts `/<skill-name>` | Rules: `GEMINI.md` or `AGENTS.md`. Skills share a 20,000-token budget, so keep them short |
| **Gemini CLI** | no skills folder | TOML files in `~/.gemini/commands/` (`prompt`, `description`, `{{args}}`, `!{shell}`) | Replaced by Antigravity CLI for some account types as of June 2026 |

Docs: [Claude Code skills](https://code.claude.com/docs/en/skills), [Codex customization](https://developers.openai.com/codex/concepts/customization), [Codex custom prompts](https://developers.openai.com/codex/custom-prompts), [Antigravity skills](https://antigravity.google/docs/skills/), [Antigravity rules](https://www.antigravity.google/docs/rules-workflows), [Gemini CLI custom commands](https://geminicli.com/docs/cli/custom-commands/).

Antigravity "workflows" are not documented on the pages checked, so thrift does not install any. Paths can change between releases: check your version's docs if something does not load.

## Always on

No command needed. The skill loads from its description and tells you what matters in one short line each:

- once, at the start, that it is on and how to change the level;
- when it read only part of a file, and which part;
- what a trim left out, and how to see the rest;
- when to compact the context or start a fresh session.

`/thrift` only changes the level.

## Pick how terse you want it

There are three levels. **lite** keeps normal grammar and only drops filler. **standard** is the default and answers in fragments. **max** is telegraphic. Switch with `/thrift lite`, `/thrift standard`, `/thrift max` or `/thrift off`. Whatever the level, error messages, code, commands, paths and numbers stay exactly as they were, and security warnings or destructive actions always get full sentences.

<p align="center"><img src="docs/demo-levels.gif" alt="The same answer at lite, standard and max levels" width="760"></p>
<p align="center"><sub>Simulated session. Token numbers are estimates (characters / 4) of the answer text only.</sub></p>

| Command | What it does |
|---|---|
| `/thrift [lite\|standard\|max\|off\|status]` | Set the reply level for the session |
| `/thrift-map [path]` | Compact repo map instead of opening files |
| `/thrift-count <files>` | Rough token estimate (chars/4) |

## The five rules, and why

**Read less.** Most wasted context is files the agent opened to look around. A search or a repo map finds the right lines first, and a 30-line range costs a fraction of the whole file. A file already in context does not need a second read unless it changed.

**Print less.** Build and test logs are the largest single source of tokens, and nearly all of it is repeated progress lines. The helper keeps the head, the tail and the error-looking lines, and says how many lines it left out. Running one test instead of the whole suite saves more than any filter.

**Write less.** Replies are billed too, and a recap of a diff the user can already see adds nothing. Terse mode cuts the filler and keeps the facts, and it never shortens an error message, code or a command.

**Delegate carefully.** A subagent starts with an empty context, so it can search wide without filling yours, but only if it returns a conclusion with file and line, not the files themselves. For a handful of tool calls it is not worth spawning one.

**Keep context small.** Long sessions drag every old tool result into every new request. Compacting or starting fresh at a task boundary, with a few lines of notes in `NOTES.md`, keeps the useful part and drops the rest.

## Helpers

Three dependency-free Python scripts, optional but handy:

| Helper | What it does |
|---|---|
| `trim.py` | Keeps the first 20 lines, the last 20 and up to 40 error-looking lines (options `-n`, `-t`, `-e`), collapses repeated lines into a count, marks every gap |
| `repomap.py` | Folder tree with line counts and top-level function and class names; skips `node_modules`, `.git`, build folders and virtual environments |
| `tokcount.py` | Characters divided by four. An estimate, not a tokenizer: use it to compare two options, not to bill anyone |

```bash
make 2>&1 | python skills/thrift/scripts/trim.py
python skills/thrift/scripts/repomap.py . --depth 3
python skills/thrift/scripts/tokcount.py src/*.py
```

On a synthetic 5k-line log, `trim.py` cut about 34.5k tokens to about 300. See [examples/before-after.md](examples/before-after.md).

## Test

```bash
pip install pytest && pytest tests/
```

## Türkçe

`thrift`, yapay zekâ kodlama ajanlarının (Claude Code, Antigravity, Codex, Gemini CLI) token tüketimini azaltan bir skill'dir. Dosyaları baştan sona okumak yerine aralık okur, uzun çıktıları kırpar, kısa yanıt verir ve bağlamı küçük tutar. Hata mesajları, kod ve komutlar olduğu gibi kalır. `/` komutu yazmanıza gerek yoktur, skill kendiliğinden açıktır ve önemli şeyleri tek satırla söyler.

Kurulum: `npx @yagizefeyavuz/thrift --claude` (bir kez çalıştırır) ya da `npm i -g @yagizefeyavuz/thrift` ardından `thrift --claude` (komutu kalıcı kurar). Kurduktan sonra yeni bir oturum açın.

## License

MIT
