#!/usr/bin/env node
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const home = os.homedir();
const targets = {
  '--claude': { skill: path.join(home, '.claude/skills/thrift'), cmds: ['claude', path.join(home, '.claude/commands')] },
  '--antigravity': { skill: path.join(home, '.gemini/antigravity/skills/thrift'), cmds: ['antigravity', path.join(home, '.gemini/antigravity/global_workflows')] },
  '--project': { skill: path.join(process.cwd(), '.agent/skills/thrift'), cmds: ['antigravity', path.join(process.cwd(), '.agent/workflows')] },
};
const flag = process.argv[2];

if (flag === '--agents-md') {
  const snip = fs.readFileSync(path.join(root, 'adapters/AGENTS.md.snippet'), 'utf8');
  fs.appendFileSync('AGENTS.md', snip);
  console.log('Appended to ./AGENTS.md');
} else if (targets[flag]) {
  const t = targets[flag];
  fs.cpSync(path.join(root, 'skills/thrift'), t.skill, { recursive: true });
  console.log(`Installed thrift to ${t.skill}`);
  fs.cpSync(path.join(root, 'commands', t.cmds[0]), t.cmds[1], { recursive: true });
  console.log(`Installed commands to ${t.cmds[1]}: /thrift, /thrift-map, /thrift-count`);
} else {
  console.log('Usage: npx @yagizefeyavuz/thrift --claude | --antigravity | --project | --agents-md');
  process.exit(flag ? 1 : 0);
}
