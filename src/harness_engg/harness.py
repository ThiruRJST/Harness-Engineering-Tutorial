import asyncio
import json
import httpx
from harness_engg.agent import runAgent



MODEL_NAME="gemma4"
messages = []


async def harness():
    while True:
        ask = await asyncio.to_thread(input, "\nyou>")
        if not ask.strip(): continue
        checkpoint = len(messages)
        messages.append({"role": "user", "content": ask})

        try:
            complete_response = await runAgent(messages=messages)
        except httpx.TimeoutException:
            del messages[checkpoint:]
            print("\nModel server timed out. Try again!")



if __name__ == "__main__":
    asyncio.run(harness())