from harness_engg.tools import tool, read_file, read_dir, write_file, run_bash


TOOLS = [
    tool(
        name="read_file",
        description="Function used to read a file.",
        fields={
            "filepath": "path of the file to be read."
        },
        run=read_file
    ),

    tool(
        name="read_dir",
        description="Function to read the given the directory.",
        fields={
            "directory_path": "path to the directory to be read."
        },
        run=read_dir
    ),

    tool(
            name="write_file",
            description="Function to write content to a new file.",
            fields={
                "path": "path for the file to be created.",
                "content": "The content that must be written to the file."
            },
            run=write_file
        ),
    
    tool(
            name="run_bash",
            description="Function to execute bash commands",
            fields={
                "command": "The bash command that needs to be executed."
            },
            run=run_bash
        )
]

DEFINITIONS = [
   t.definition
   for t in TOOLS
]
REGISTRY = {t.definition["function"]["name"]: t for t in TOOLS}
