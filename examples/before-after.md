# Measured savings (chars/4 estimate, `tokcount.py`)

| Case | Raw | With thrift | Saved |
|---|---|---|---|
| 5,001-line build/test log (one error line) | ~34,586 tokens | ~301 (`trim.py`) | ~99% |
| Orienting in a small repo | opening all scripts ≈ 822 | `repomap.py` ≈ 80 | ~90% |

Synthetic inputs: results on real projects vary. The instruction rules (read ranges, terse replies) are not measured here.
Reproduce: `python skills/thrift/scripts/trim.py < log.txt | python skills/thrift/scripts/tokcount.py`
