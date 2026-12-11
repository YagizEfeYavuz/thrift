---
description: Set thrift terse reply level (lite, standard, max, off) or show status
argument-hint: [lite|standard|max|off|status]
---

Set thrift's reply level for the rest of this session to: $ARGUMENTS

- `lite`: normal grammar, no filler.
- `standard`: fragments and symbols, no filler (default).
- `max`: telegraphic.
- `off`: stop terse mode and answer normally.
- empty or `status`: do not change anything, just say the current level.

Follow the thrift skill's rules from now on. Keep error messages, code, commands, paths and numbers verbatim, and use full sentences for security warnings and destructive actions. Reply with one short line confirming the level.
