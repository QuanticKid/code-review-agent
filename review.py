import asyncio
import sys

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    TextBlock,
    query,
)

SYSTEM_PROMPT = """You are an experienced code reviewer.
Read the code in the current folder and find real problems:
bugs, security issues, unclear code. Skip nitpicks.
For each problem give: file, line, what is wrong, how to fix it.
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
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)
        elif isinstance(message, ResultMessage):
            print("\n---")
            print(f"Turns: {message.num_turns}, cost estimate: ${message.total_cost_usd:.3f}")


asyncio.run(main(sys.argv[1]))