import os
from dataclasses import dataclass
from typing import Callable
from pathlib import Path
import subprocess


@dataclass
class Tool:
    definition: dict
    run: Callable


async def read_file(filepath: str):

    path = Path(filepath)
    if not path.exists():
        return f"Error: {filepath} does not exist"
    if not path.is_file():
        return f"Error: {filepath} is not a file"
        
    return path.read_text(encoding="utf-8", errors="replace")

async def read_dir(directory_path: str):
    path = Path(directory_path)
    if not path.is_dir():
        return f"Error: {directory_path} is not a directory"

    entries = sorted(path.iterdir(), key=lambda e: (e.is_file(), e.name.lower()))
    if not entries:
        return f"{directory_path} is empty"
    return "\n".join(f"{e.name}/" if e.is_dir() else e.name for e in entries)

async def write_file(path: str, content: str):
    Path(path).write_text(content)
    return f"Wrote {len(content)} characters to {path}"


async def run_bash(command: str):
    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )

    return {
        "stdout": result.stdout,
        "stderr": result.stderr,
        "returncode": result.returncode
    }


def tool(name: str, description: str, fields: dict[str, str], run: Callable) -> Tool:
    return Tool(
        definition={
            "type": "function",
            "function": {
                "name": name,
                "description": description,
                "parameters": {
                    "type": "object",
                    "properties": {
                        key: {"type": "string", "description": about}
                        for key, about in fields.items()
                    },
                    "required": list(fields),
                }
            }
        },
        run=run,
    )

async def runTool(name: str, arguments: dict):
    if (name == "read_file"):
        return await read_file(arguments["filepath"])
    elif (name == "read_dir"):
        return await read_dir(arguments["directory_path"])
    elif (name == "write_file"):
        return await write_file(path=arguments["path"], content=arguments["content"])
    elif (name == "run_bash"):
        return await run_bash(command=arguments["command"])
    raise Exception("Unknown Tool")