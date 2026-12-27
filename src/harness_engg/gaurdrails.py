import json
import asyncio


MAX_STEPS = 25
MAX_TOKENS = 300_000
SAFE_TOOLS = ["read_file", "read_dir"]


async def ask_permission(tool_name: str, arguments: str):
    if tool_name in SAFE_TOOLS:
        return True
    print(f"\n⚠ The agent wants to use: {tool_name}")
    print(json.dumps(arguments, indent=2, ensure_ascii=False))
    answer = await asyncio.to_thread(input, "Allow? [y/N]")
    return answer.strip().lower() in ("y", "yes")