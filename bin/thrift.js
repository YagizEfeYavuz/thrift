#!/usr/bin/env node
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const targets = {
  '--claude': path.join(os.homedir(), '.claude/skills/thrift'),
  '--antigravity': path.join(os.homedir(), '.gemini/antigravity/skills/thrift'),
  '--project': path.join(process.cwd(), '.agent/skills/thrift'),
};
const flag = process.argv[2];

if (flag === '--agents-md') {
  const snip = fs.readFileSync(path.join(root, 'adapters/AGENTS.md.snippet'), 'utf8');
  fs.appendFileSync('AGENTS.md', snip);
  console.log('Appended to ./AGENTS.md');
} else if (targets[flag]) {
  fs.cpSync(path.join(root, 'skills/thrift'), targets[flag], { recursive: true });
  console.log(`Installed thrift to ${targets[flag]}`);
} else {
  console.log('Usage: npx @yagizefeyavuz/thrift --claude | --antigravity | --project | --agents-md');
  process.exit(flag ? 1 : 0);
}
