# Riverside Library Assistant — RAG + MCP

Independent AI-assisted learning project. This uses fictional library data, not the Campus Mart assessment starter kit. Do not submit it as independently authored assessed work.

## Architecture

Question → local LLM agent → policy retrieval (embeddings + in-memory vector index), catalogue lookup (FastMCP over stdio), or refusal. Tool results return to the LLM, which produces the answer. The catalogue is a simulated dictionary, not a real library system.

## Setup (Windows PowerShell)

Install Python 3.12 and Ollama first. Open a terminal in this folder.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ollama pull nomic-embed-text
ollama pull qwen3.5:4b
```

If script activation is blocked, use `.\.venv\Scripts\python.exe` in place of `python` without activating. Start the Ollama application if it is not running. If the selected chat tag is unavailable, install a tool-capable Ollama model and set `$env:CHAT_MODEL` to its exact tag. No API key is required for local Ollama.

## Run

```powershell
python -m unittest discover -s tests -v
python catalogue_server.py
```

Stop the standalone server using Ctrl+C. The agent will launch its own MCP subprocess.

```powershell
python agent.py
python agent.py --interactive
```

The default command asks five sample questions and reports actual ToolMessage names, not a hard-coded tool trace. The interactive command accepts custom questions. The process may take longer on CPU.

## Expected behaviour (not captured execution results)

| Sample | Expected source | Expected information |
|---|---|---|
| Loan duration | find_library_rules | 14 days |
| Database Systems | lookup_book | zero copies, B4 |
| Study room food | find_library_rules | not allowed |
| Python Basics and borrowing limit | both | 3 copies, max 4 books |
| Architect | none | refusal |

LLM tool routing and factual grounding are probabilistic. The prompt and no-tool guard are not a proof that all answers are supported; inspect the actual outputs. No production claims are made.

## GitHub

Create a new repository for this independent project, then run:

```powershell
git init
git add .
git status
git commit -m "Add independent library RAG and MCP demo"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/library-rag-mcp-practice.git
git push -u origin main
```

Replace the URL with your own. Never commit credentials. Screenshots are intentionally empty: capture real runs yourself.

## Verification and references

Python syntax and catalogue unit tests were checked when this archive was created. The full Ollama/LangChain/FastMCP integration has not been run in the creation environment (dependencies and local models unavailable); run locally and resolve version-specific issues if needed. Dependencies are not locked.

- https://docs.langchain.com/
- https://github.com/langchain-ai/langchain-mcp-adapters
- https://gofastmcp.com/
- https://docs.ollama.com/
