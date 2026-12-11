---
name: thrift-count
description: Rough token estimate (characters / 4) for files or stdin. Use to check what a file or output would cost before reading it, or when the user types /thrift-count <files>.
---

# thrift-count

Run the helper from the sibling `thrift` skill folder (`thrift/scripts/tokcount.py`):

`python <skills-dir>/thrift/scripts/tokcount.py <files>`

Report per-file numbers and the total, one short line each. It is an estimate, not a tokenizer.
