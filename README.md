# thrift

[![npm](https://img.shields.io/npm/v/@yagizefeyavuz/thrift?color=2f5bea)](https://www.npmjs.com/package/@yagizefeyavuz/thrift)
[![license](https://img.shields.io/github/license/YagizEfeYavuz/thrift?color=1f7a4d)](LICENSE)
[![tests](https://github.com/YagizEfeYavuz/thrift/actions/workflows/test.yml/badge.svg)](https://github.com/YagizEfeYavuz/thrift/actions)
[![site](https://img.shields.io/badge/site-live-1c1b17)](https://yagizefeyavuz.github.io/thrift/)

<p align="center"><img src="docs/demo.svg" alt="Terminal demo: installing thrift and trimming a log from 34586 to 301 tokens" width="760"></p>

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
npx @yagizefeyavuz/thrift --claude   # or --antigravity | --project | --agents-md
```
Or from source:
```bash
git clone https://github.com/YagizEfeYavuz/thrift && cd thrift
./install.sh --claude        # ~/.claude/skills/thrift
./install.sh --antigravity   # ~/.gemini/antigravity/skills/thrift
./install.sh --project       # ./.agent/skills/thrift
./install.sh --agents-md     # append rules to ./AGENTS.md (Codex, others)
```
Verify the Antigravity/other-agent skill paths against your version's docs. Paths differ between releases.

## Slash commands
The installer also adds three commands (Claude Code `commands/`, Antigravity workflows):

| Command | What it does |
|---|---|
| `/thrift [lite\|standard\|max\|off\|status]` | Set the reply level for the session |
| `/thrift-map [path]` | Compact repo map instead of opening files |
| `/thrift-count <files>` | Rough token estimate (chars/4) |

Antigravity's global workflows folder (`~/.gemini/antigravity/global_workflows`) is not verified against every release. If `/thrift` does not show up, use `./install.sh --project` and check your version's docs.

## Test
```bash
pip install pytest && pytest tests/
```

## Türkçe
`thrift`, yapay zekâ kodlama ajanlarının (Claude Code, Antigravity, Codex…) token tüketimini azaltan bir skill'dir: dosyaları tamamen okumak yerine aralık okur, uzun çıktıları kırpar, kısa yanıt verir ve bağlamı küçük tutar. Kurulum için yukarıdaki `install.sh` seçeneklerini kullanın.

## License
MIT
