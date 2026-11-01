# Evaluation results

Date: 2026-11-01. One run per model and set, after isolating the agent
from account settings (`setting_sources=[]`, `strict_mcp_config=True`).

| Set | Model | Found | Bonus | Noise | Turns | Cost |
|---|---|---|---|---|---|---|
| buggy_app | sonnet | 7/7 | yes (timing) | 0 | 4 | $0.023 |
| buggy_app | opus | 7/7 | yes (timing) | 1 (`clamp`) | 4 | $0.049 |
| hard_app | sonnet | 5/5 | – | 0–1 (`page_size` check) | 5 | $0.034 |
| hard_app | opus | 5/5 | – | 2 (`chunks`, `page_size` check) | 5 | $0.073 |

Noise = remarks about code marked as clean in the answer files.
The race condition in `reserve` is marked neutral and not counted.

## Observations

- Both models found every planted bug on both sets.
- Opus reports more noise and costs about twice as much.
- Opus gives better fixes. For the connection leak in `db.py`, sonnet
  suggested `with sqlite3.connect(...)`, which does not close the
  connection in sqlite3. Opus pointed out this trap and used `close()`.
  "Found the bug" does not measure whether the fix is correct.
- Sonnet on hard_app cost $0.065 before isolation and $0.034 after.
  Possibly less context from MCP servers and user settings, but this
  is one run, so it is a hypothesis, not a result.

## Conclusion

Sonnet is the default: cheaper and less noisy. Opus is worth it when
the quality of suggested fixes matters.