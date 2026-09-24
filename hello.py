import asyncio
from claude_agent_sdk import query


async def main():
    async for message in query(prompt="Reply with one word: are you working?"):
        print(message)


asyncio.run(main())