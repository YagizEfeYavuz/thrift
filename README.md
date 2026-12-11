# thrift

An agent skill that makes AI coding agents (Claude Code, Antigravity, Codex, Gemini CLI, anything that reads `SKILL.md` or `AGENTS.md`) spend fewer tokens.

It teaches five habits: **read less, print less, write less, delegate carefully, keep context small.** It also ships three dependency-free Python helpers.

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

## Test
```bash
pip install pytest && pytest tests/
```

## Türkçe
`thrift`, yapay zekâ kodlama ajanlarının (Claude Code, Antigravity, Codex…) token tüketimini azaltan bir skill'dir: dosyaları tamamen okumak yerine aralık okur, uzun çıktıları kırpar, kısa yanıt verir ve bağlamı küçük tutar. Kurulum için yukarıdaki `install.sh` seçeneklerini kullanın.

## License
MIT
