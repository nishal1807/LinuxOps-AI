# Linux Operations Assistant

An AI-assisted, safety-first interface for investigating Linux systems through natural language. The application turns a request into an explainable command plan, validates every command, asks for confirmation before state changes, and executes through `subprocess.run` without a shell.

## Architecture

React + TypeScript + Vite frontend -> FastAPI API -> planner/provider abstraction -> safety validator -> non-shell executor -> Linux host.

The current planner is deterministic and works without an API key. The `backend/ai` package provides the provider prompt and JSON parser boundary for OpenAI, Ollama, or another local model to be added without exposing credentials to the browser.

## Features

- Live CPU, memory, disk, process, and uptime telemetry via `psutil`
- Natural-language plans for diagnostics, disk usage, SSH status/restart, and Python file searches
- Safe, moderate, and dangerous command classification
- Shell chaining/substitution rejection, command timeout, and confirmation gating
- Terminal output, copy/clear controls, and recent request history
- Beginner-readable explanations and structured Pydantic API responses

## Run Locally

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

In another terminal, install the frontend dependencies and start Vite:

```bash
cd frontend
npm install
npm run dev -- --host 0.0.0.0
```

Open the Vite URL, normally `http://localhost:5173`. The API is available at `http://localhost:8000/api`.

## Oracle Linux via VS Code Remote SSH

Install Python 3.9+, Node.js 18+, and Git on the Oracle Linux host. In VS Code, install **Remote - SSH**, connect to the host, open this directory, and run the commands above in the integrated terminal. Forward ports `8000` and `5173` when prompted. This workspace was verified on a RHEL-compatible CentOS Stream 9 host; Oracle Linux 8/9 uses the same `dnf` family of commands.

## Safety Model

Allowlisted read-only programs such as `df`, `free`, `uptime`, `ps`, `find`, and service status checks are safe. Other commands are moderate by default and require explicit confirmation. Recursive deletion, filesystem formatting, raw disk writes, partitioning, reboot/shutdown, firewall changes, and shell chaining are blocked by the executor. The model never receives a direct execution path.

## Environment

Copy `.env.example` to `.env` when configuring a provider. Supported settings include `AI_PROVIDER`, `OPENAI_API_KEY`, and `COMMAND_TIMEOUT`. Never commit `.env` or credentials.

## Tests

```bash
.venv/bin/python -m pytest -q
```

## Future Improvements

Add authenticated multi-user sessions, durable encrypted history, Ollama/OpenAI adapters, richer document extraction, audit log rotation, and a dedicated privilege broker for carefully scoped administrator actions.