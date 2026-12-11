#!/usr/bin/env bash
# Same targets as bin/thrift.js, without Node.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
skills() { mkdir -p "$1"; for d in "$here"/skills/*/; do cp -r "$d" "$1/"; echo "  $1/$(basename "$d")"; done; }
case "${1:-}" in
  --claude)         skills "$HOME/.claude/skills" ;;
  --antigravity)    skills "$HOME/.gemini/config/skills" ;;
  --project)        skills "$(pwd)/.agents/skills" ;;
  --codex)          skills "$HOME/.agents/skills" ;;
  --codex-prompts)  mkdir -p "$HOME/.codex/prompts"; cp "$here"/commands/codex/*.md "$HOME/.codex/prompts/"; echo "  $HOME/.codex/prompts" ;;
  --gemini)         mkdir -p "$HOME/.gemini/commands" "$HOME/.gemini/thrift"; cp "$here"/commands/gemini/*.toml "$HOME/.gemini/commands/"; cp -r "$here/skills/thrift/scripts" "$HOME/.gemini/thrift/"; echo "  $HOME/.gemini/commands" ;;
  --agents-md)      cat "$here/adapters/AGENTS.md.snippet" >> AGENTS.md; echo "  ./AGENTS.md (appended)" ;;
  *) echo "Usage: $0 --claude | --antigravity | --project | --codex | --codex-prompts | --gemini | --agents-md"; exit 1 ;;
esac
