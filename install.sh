#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
case "${1:-}" in
  --claude)      dest="${HOME}/.claude/skills/thrift" ;;
  --antigravity) dest="${HOME}/.gemini/antigravity/skills/thrift" ;;
  --project)     dest="$(pwd)/.agent/skills/thrift" ;;
  --agents-md)   cat "$here/adapters/AGENTS.md.snippet" >> AGENTS.md; echo "Appended to ./AGENTS.md"; exit 0 ;;
  *) echo "Usage: $0 --claude | --antigravity | --project | --agents-md"; exit 1 ;;
esac
mkdir -p "$dest"
cp -r "$here/skills/thrift/." "$dest/"
echo "Installed thrift to $dest"
