#!/usr/bin/env node
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const home = os.homedir();
const skillDirs = fs.readdirSync(path.join(root, 'skills'));
const copy = (src, dest) => { fs.cpSync(src, dest, { recursive: true }); console.log(`  ${dest}`); };
const skills = (dest) => { for (const d of skillDirs) copy(path.join(root, 'skills', d), path.join(dest, d)); };

const targets = {
  // Claude Code: each skill folder is also a slash command (/thrift, /thrift-map, /thrift-count)
  '--claude': () => skills(path.join(home, '.claude/skills')),
  // Antigravity (App, CLI, IDE): global skills folder
  '--antigravity': () => skills(path.join(home, '.gemini/config/skills')),
  // Antigravity workspace skills (.agents/skills; legacy .agent/skills is still read)
  '--project': () => skills(path.join(process.cwd(), '.agents/skills')),
  // Codex: user-wide skills folder
  '--codex': () => skills(path.join(home, '.agents/skills')),
  // Codex custom prompts (deprecated by OpenAI, still work): /prompts:thrift
  '--codex-prompts': () => copy(path.join(root, 'commands/codex'), path.join(home, '.codex/prompts')),
  // Gemini CLI custom commands (TOML) plus the scripts they call
  '--gemini': () => {
    copy(path.join(root, 'commands/gemini'), path.join(home, '.gemini/commands'));
    copy(path.join(root, 'skills/thrift/scripts'), path.join(home, '.gemini/thrift/scripts'));
  },
  '--agents-md': () => {
    fs.appendFileSync('AGENTS.md', fs.readFileSync(path.join(root, 'adapters/AGENTS.md.snippet'), 'utf8'));
    console.log('  ./AGENTS.md (appended)');
  },
};

const flag = process.argv[2];
if (targets[flag]) {
  console.log(`Installing thrift (${flag}):`);
  targets[flag]();
} else {
  console.log(`Usage: npx @yagizefeyavuz/thrift <${Object.keys(targets).join(' | ')}>`);
  process.exit(flag ? 1 : 0);
}
