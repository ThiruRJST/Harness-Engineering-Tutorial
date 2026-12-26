import asyncio
import json
import httpx
from harness_engg.tools import runTool
from harness_engg.coding_tools import DEFINITIONS



MODEL_NAME="Qwen4-35B-A3B"
messages = []


async def runAgent(messages: list):
    async with httpx.AsyncClient() as client:
        while True:
            full_content = ""
            tool_calls = {}

            print("AI: ", end="", flush=True)

            async with client.stream(
                "POST",
                "http://127.0.0.1:8080/v1/chat/completions",
                json={
                    "model": MODEL_NAME,
                    "messages": messages,
                    "stream": True,
                    "max_tokens": 16000,
                    "tools": DEFINITIONS
                }
            ) as response:

                response.raise_for_status()

                async for line in response.aiter_lines():
                    if not line.startswith("data: "):
                        continue
                    data = line.removeprefix("data: ")
                    if data == "[DONE]":
                        break

                    chunk = json.loads(data)
                    if not chunk.get("choices"):
                        continue
                    delta = chunk["choices"][0]["delta"]
                    token = delta.get("content", "")
                    full_content += token
                    print(token, end="", flush=True)

                    #Tool calls
                    for tc in delta.get("tool_calls") or []:
                        call = tool_calls.setdefault(
                            tc["index"], 
                            {
                                "id": "",
                                "type": "function",
                                "function": {"name": "", "arguments": ""},
                            }
                        )
                        fn = tc.get("function") or {}
                        call["id"] = tc.get("id") or call["id"]
                        call["function"]["name"] += fn.get("name") or ""
                        call["function"]["arguments"] += fn.get("arguments") or ""

            print("\n")
            assistant_msg = {"role": "assistant", "content": full_content}
            if tool_calls:
                assistant_msg["tool_calls"] = list(tool_calls.values())
                        
            messages.append(assistant_msg)

            if not tool_calls:
                return messages

            for call in tool_calls.values():
                args = json.loads(call["function"]["arguments"] or "{}")

                print("...Using Tool...")
                print(f"Using {call["function"]["name"]}")
                
                result = await runTool(name=call["function"]["name"], arguments=args)

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": call["id"],
                        "content": str(result)
                    }
                )

