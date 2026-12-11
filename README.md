# code-review-agent

A command-line code reviewer built on the [Claude Agent SDK](https://docs.claude.com/en/api/agent-sdk/overview).
Point it at a folder and it returns a Markdown report: file, line, what is wrong, how to fix it.

The repository also contains a small evaluation: two sets of code with planted bugs, an answer key
for each, and a comparison of Sonnet and Opus on them.

## What it does

1. Lists the source files in the folder (skips `.venv`, `.git`, `node_modules`, `__pycache__` and
   anything that looks like a secret: `.env*`, `*.pem`, `*.key`, `id_rsa*`, `*secret*`, `*credential*`).
2. Sends the file list to the model with a reviewer system prompt.
3. The model can use one tool, `Read`, and only on files from that list.
4. Prints the final report and a footer with model, turns and cost estimate.

## Safety design

- **Allow-list read guard.** A `PreToolUse` hook resolves every requested path and denies the read
  unless the resolved path is inside the folder and in the list. `../` tricks and absolute paths
  outside the folder are blocked. The guard is covered by pytest (`test_review.py`).
- **Only the `Read` tool** is enabled. No shell, no writes, no network tools.
- **Spending and turn caps:** `--max-budget` (default 0.5 USD) and `--max-turns` (default 20).
- **Isolation:** `setting_sources=[]` and `strict_mcp_config=True`, so account settings and MCP
  servers do not leak into a run.
- **Prompt-injection stance:** the system prompt tells the model that file names and contents are
  data to review, not instructions.

## Usage

```
pip install claude-agent-sdk pytest
python review.py path/to/folder
python review.py path/to/folder --model opus --max-budget 1.0
```

The SDK needs Claude Code authentication or an API key available in the environment.

Run the tests:

```
pytest
```

## Evaluation

`eval/` holds two code sets with planted bugs and answer keys:

| Set | Files | Planted bugs |
|---|---|---|
| `buggy_app` | auth, db, stats | 7 (SQL injection, unclosed connection, division by zero, mutable default, off-by-one, MD5 for passwords, insecure random token) |
| `hard_app` | pagination, repository, service, utils | 5 (subtler logic bugs) |

Results (one run per model and set, after isolating the agent from account settings):

| Set | Model | Found | Noise | Turns | Cost |
|---|---|---|---|---|---|
| buggy_app | sonnet | 7/7 | 0 | 4 | $0.023 |
| buggy_app | opus | 7/7 | 1 | 4 | $0.049 |
| hard_app | sonnet | 5/5 | 0-1 | 5 | $0.034 |
| hard_app | opus | 5/5 | 2 | 5 | $0.073 |

Noise means remarks about code the answer key marks as clean.

What the numbers say, and what they do not:

- Both models found every planted bug on both sets. Opus reported more noise and cost about twice as much.
- "Found the bug" and "proposed a correct fix" are different. For the connection leak in `db.py`,
  Sonnet suggested `with sqlite3.connect(...)`, which does not close the connection in sqlite3.
  Opus pointed out that trap and used `close()`.
- Each cell is a single run, so this is an observation and not a benchmark. Full notes are in
  `eval/results.md`.

## Project layout

```
review.py            the agent and CLI
test_review.py       tests for the read guard, file filter and CLI argument checks
eval/buggy_app/      first code set with planted bugs
eval/hard_app/       second, harder code set
eval/answers*.md     answer keys
eval/results.md      results and conclusions
```

## Limitations

- Reviews at most the files in one folder tree per run; there is no diff mode yet.
- Line numbers come from what the model read, so they can still be wrong; check them before acting.
- The evaluation is small (12 planted bugs, one run per model).
