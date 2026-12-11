# thrift

[![npm](https://img.shields.io/npm/v/@yagizefeyavuz/thrift?color=2f5bea)](https://www.npmjs.com/package/@yagizefeyavuz/thrift)
[![license](https://img.shields.io/github/license/YagizEfeYavuz/thrift?color=1f7a4d)](LICENSE)
[![tests](https://github.com/YagizEfeYavuz/thrift/actions/workflows/test.yml/badge.svg)](https://github.com/YagizEfeYavuz/thrift/actions)
[![site](https://img.shields.io/badge/site-live-1c1b17)](https://yagizefeyavuz.github.io/thrift/)

<p align="center"><img src="docs/demo.svg" alt="Terminal demo: installing thrift and trimming a log from 34586 to 301 tokens" width="760"></p>

<p align="center"><img src="docs/demo-compare.gif" alt="Simulated Claude Code session, without thrift versus with thrift: about 52,200 versus 878 tokens of context" width="900"></p>
<p align="center"><sub>Simulated session on synthetic data. Regenerate with <code>python tools/make_demo_gif.py</code>.</sub></p>

An agent skill that makes AI coding agents (Claude Code, Antigravity, Codex, Gemini CLI, anything that reads `SKILL.md` or `AGENTS.md`) spend fewer tokens.

It teaches five habits: **read less, print less, write less, delegate carefully, keep context small.** Chat replies get terse (`lite`, `standard` or `max`), but error messages, code, commands, paths and numbers stay verbatim, and safety warnings or destructive actions always get full sentences. It also ships three dependency-free Python helpers.

| Helper | What it does |
|---|---|
| `trim.py` | Filters stdin: keeps head, tail and error lines, collapses repeats |
| `repomap.py` | Compact repo tree with line counts and top-level symbols |
| `tokcount.py` | Rough token estimate (chars/4) |

Site: https://yagizefeyavuz.github.io/thrift/

On a synthetic 5k-line log, `trim.py` cut ~34.5k tokens to ~300. See [examples/before-after.md](examples/before-after.md).

## Install
```bash
npx @yagizefeyavuz/thrift --claude       # Claude Code
npx @yagizefeyavuz/thrift --antigravity  # Antigravity (App, CLI, IDE)
npx @yagizefeyavuz/thrift --codex        # Codex
npx @yagizefeyavuz/thrift --gemini       # Gemini CLI custom commands
npx @yagizefeyavuz/thrift --project      # Antigravity workspace skills (./.agents/skills)
npx @yagizefeyavuz/thrift --agents-md    # any agent that reads AGENTS.md
```
Or from source, same flags: `./install.sh --claude` (no Node needed). `--codex-prompts` also installs the legacy Codex prompts.

## Always on
No command needed. The skill loads from its description and tells you what matters in one short line: that it is on (once), when it read only part of a file, what a trim omitted, and when to compact or start fresh. `/thrift` only changes the level.

## How each agent loads it

| Agent | Skill location | Slash commands | Notes |
|---|---|---|---|
| **Claude Code** | `~/.claude/skills/<name>/SKILL.md` | A skill is also a command: `/thrift`, `/thrift-map`, `/thrift-count`. Old `commands/*.md` files still work | Skills are the recommended format, commands were merged into them |
| **Codex** (OpenAI) | `~/.agents/skills/` (user), `.agents/skills/` (repo) | Skills are invoked explicitly or implicitly. Custom prompts (`~/.codex/prompts/*.md`, `/prompts:thrift`) are **deprecated** | Persistent rules: `~/.codex/AGENTS.md` |
| **Antigravity** | `~/.gemini/config/skills/` (global), `.agents/skills/` (workspace; legacy `.agent/skills` still read) | In the CLI every skill becomes a slash command; the App accepts `/<skill-name>` | Rules: `GEMINI.md` or `AGENTS.md`. Skills share a 20,000-token budget, so keep them short |
| **Gemini CLI** | no skills folder | TOML files in `~/.gemini/commands/` (`prompt`, `description`, `{{args}}`, `!{shell}`) | Replaced by Antigravity CLI for some account types as of June 2026 |

Docs: [Claude Code skills](https://code.claude.com/docs/en/skills), [Codex customization](https://developers.openai.com/codex/concepts/customization), [Codex custom prompts](https://developers.openai.com/codex/custom-prompts), [Antigravity skills](https://antigravity.google/docs/skills/), [Antigravity rules](https://www.antigravity.google/docs/rules-workflows), [Gemini CLI custom commands](https://geminicli.com/docs/cli/custom-commands/).

Antigravity "workflows" are not documented on the pages checked, so thrift does not install any. Paths can change between releases: check your version's docs if something does not load.

## Commands
| Command | What it does |
|---|---|
| `/thrift [lite\|standard\|max\|off\|status]` | Set the reply level for the session |
| `/thrift-map [path]` | Compact repo map instead of opening files |
| `/thrift-count <files>` | Rough token estimate (chars/4) |

## Test
```bash
pip install pytest && pytest tests/
```

## Türkçe
`thrift`, yapay zekâ kodlama ajanlarının (Claude Code, Antigravity, Codex…) token tüketimini azaltan bir skill'dir: dosyaları tamamen okumak yerine aralık okur, uzun çıktıları kırpar, kısa yanıt verir ve bağlamı küçük tutar. Kurulum için yukarıdaki `install.sh` seçeneklerini kullanın.

## License
MIT
