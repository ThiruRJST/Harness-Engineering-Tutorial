import os


async def readFile(filepath: str):
    if os .path.exists(filepath):
        with open(filepath, "r", encoding="utf=8") as file:
            return file.read()

    return ""


tools = [{
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read the file using its path.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string", "description": "path of the file to be read."}
                },
                "required": ["filepath"]
            }
        }
}]


async def runTool(name: str, arguments: dict):
    if (name == "read_file"):
        return await readFile(arguments["filepath"])
    raise Exception("Unknown Tool")