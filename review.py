import asyncio
import sys

from claude_agent_sdk import ClaudeAgentOptions, ResultMessage, query

SYSTEM_PROMPT = """You are an experienced code reviewer.
Read the code in the current folder and find real problems:
bugs, security issues, unclear code. Skip nitpicks.
For each problem give: file, line, what is wrong, how to fix it.
Ignore these folders completely: .venv, venv, .git, __pycache__, node_modules.
Write the final report in Markdown."""


async def main(path):
    options = ClaudeAgentOptions(
        cwd=path,
        system_prompt=SYSTEM_PROMPT,
        tools=["Read", "Grep", "Glob"],
        allowed_tools=["Read", "Grep", "Glob"],
        model="sonnet",
        max_turns=10,
    )

    async for message in query(prompt="Review the code in this folder.", options=options):
        if isinstance(message, ResultMessage):
            print(message.result)
            cost = message.total_cost_usd
            cost_str = f"${cost:.3f}" if cost is not None else "n/a"
            print("\n---")
            print(f"Turns: {message.num_turns}, cost estimate: {cost_str}")


asyncio.run(main(sys.argv[1]))