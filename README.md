# harness-engg (AI Generated while testing the tools)

A minimal AI **agent harness** built from scratch in Python. It implements an interactive agentic loop that streams responses from a local OpenAI-compatible LLM server, supports tool calling (function calling), and gives the model access to file and shell tools — similar in spirit to a coding agent.

## Special Thanks

1. I would like to convey my special thanks to [Basalt](https://github.com/jesdga95/basalt) library developers which allowed me to run **Qwen4-35B-A3B** model with a generation speed of 600tokens/sec in my single RTX 5080


![Benchmark-image](basalt-qwen4-35b-a3b.png)

2. Finally a bigger thanks to [AIE channel](https://www.youtube.com/watch?v=hUCn9ZnXujQ) for teaching me it to develop from scratch. 

## What it does

- Runs an interactive REPL in your terminal (`you>` prompt)
- Streams chat completions from a local LLM server (OpenAI-compatible `/v1/chat/completions` API)
- Parses tool calls from streamed response deltas
- Executes tools and feeds results back to the model until it responds without tool calls

## Project status

- [x] Interactive REPL (`harness.py`)
- [x] Streaming chat completions (SSE parsing from OpenAI-compatible API)
- [x] Tool-call parsing from streamed deltas
- [x] Agentic loop — execute tools, feed results back, repeat until done
- [x] `read_file` tool
- [x] `read_dir` tool
- [x] `write_file` tool
- [x] `run_bash` tool
- [x] Tool definition generation from a registry (`coding_tools.py`)
- [ ] Guardrails (input/output validation, command allowlists, path restrictions, etc.)

## Project structure

```
src/harness_engg/
├── __init__.py        # Package entry point
├── harness.py         # Interactive REPL / entry point
├── agent.py           # Core agent loop (LLM streaming + tool-call handling)
├── tools.py           # Tool implementations + JSON definition helper
└── coding_tools.py    # Tool registry and definitions
```

## Available tools

| Tool | Description |
|---|---|
| `read_file` | Read the contents of a file |
| `read_dir` | List entries in a directory |
| `write_file` | Write content to a file |
| `run_bash` | Execute a bash command |

## Requirements

- **Python >= 3.12**
- **[uv](https://docs.astral.sh/uv/)** for environment and dependency management
- A running **OpenAI-compatible LLM server** (e.g. llama.cpp, Ollama, LM Studio) at `http://127.0.0.1:8080`

### Dependencies

| Package | Purpose |
|---|---|
| `httpx` | Async HTTP client for streaming LLM responses |
| `requests` | HTTP utilities |
| `langchain` | (planned) agent/chain tooling |

## Setup

### 1. Install uv

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Or with pip:

```bash
pip install uv
```

### 2. Clone and enter the project

```bash
git clone <your-repo-url>
cd harness-engg
```

### 3. Sync dependencies

uv creates the virtual environment (`.venv/`) and installs all dependencies from `uv.lock`:

```bash
uv sync
```

> uv will pick a Python version >= 3.12 automatically. To pin a specific version, run:
>
> ```bash
> uv python pin 3.12
> ```

### 4. Activate the environment (optional)

```bash
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows
```

You can also skip activation and prefix commands with `uv run`.

## Running

Start your local LLM server first (exposing an OpenAI-compatible API on port `8080`), then:

```bash
uv run python -m harness_engg.harness
```

Or, with the venv activated:

```bash
python -m harness_engg.harness
```

You'll get an interactive prompt:

```
you> read the README.md file
AI: ...
...Using Tool...
Using read_file
```

> **Note:** The model name is configured in `src/harness_engg/agent.py` (`MODEL_NAME`). Make sure it matches the model your server is serving.

## Common uv commands

```bash
uv sync                          # install/sync all dependencies
uv add <package>                 # add a new dependency
uv remove <package>              # remove a dependency
uv lock                          # regenerate uv.lock
uv run <command>                 # run a command inside the project env
uv python pin <version>          # pin the project Python version
```

## License

Personal project — feel free to use and learn from it.