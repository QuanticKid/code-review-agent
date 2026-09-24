import argparse
import asyncio
import sys
from pathlib import Path

from claude_agent_sdk import ClaudeAgentOptions, ClaudeSDKError, ResultMessage, query

SYSTEM_PROMPT = """You are an experienced code reviewer.
Read the code in the current folder and find real problems:
bugs, security issues, unclear code. Skip nitpicks.
For each problem give: file, line, what is wrong, how to fix it.
Ignore these folders completely: .venv, venv, .git, __pycache__, node_modules.
Write the final report in Markdown."""


async def review(path, max_turns):
    options = ClaudeAgentOptions(
        cwd=path,
        system_prompt=SYSTEM_PROMPT,
        tools=["Read", "Grep", "Glob"],
        allowed_tools=["Read", "Grep", "Glob"],
        model="sonnet",
        max_turns=max_turns,
        max_budget_usd=0.5,
    )

    result = None
    try:
        async for message in query(prompt="Review the code in this folder.", options=options):
            if isinstance(message, ResultMessage):
                result = message
    except ClaudeSDKError as error:
        print(f"Review failed: {error}", file=sys.stderr)
        return 1

    if result is None:
        print("Review failed: no result received", file=sys.stderr)
        return 1

    cost = result.total_cost_usd
    cost_str = f"${cost:.3f}" if cost is not None else "n/a"
    footer = f"Turns: {result.num_turns}, cost estimate: {cost_str}"

    if result.is_error or result.result is None:
        print(f"Review failed: {result.subtype}", file=sys.stderr)
        print(footer, file=sys.stderr)
        return 1

    print(result.result)
    print("\n---")
    print(footer)
    return 0


def main():
    parser = argparse.ArgumentParser(description="AI code review agent")
    parser.add_argument("path", help="folder to review")
    parser.add_argument("--max-turns", type=int, default=20)
    args = parser.parse_args()

    if not Path(args.path).is_dir():
        sys.exit(f"Not a folder: {args.path}")

    sys.exit(asyncio.run(review(args.path, args.max_turns)))


if __name__ == "__main__":
    main()