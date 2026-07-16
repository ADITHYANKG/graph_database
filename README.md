# Graph Database Learning Workspace

A multi-project workspace for experimenting with:
- Knowledge-graph extraction from text
- Hybrid Graph RAG (Neo4j + FAISS + OpenAI)
- LangChain/LangGraph agent patterns and notebooks

This repository contains three main areas:
- `graph_database/`: notebook-driven knowledge graph experiments
- `graph_rag/`: runnable Python Graph RAG pipeline
- `langgraph/`: LangChain/LangGraph scripts and learning notebooks

## Repository Structure

```text
Graph_database/
  graph_database/
    knownledge_graph.ipynb
  graph_rag/
    app.py
    config.py
    requirements.txt
    test.py
    data/
      sample.txt
    index/
      faiss.index
    rag/
      answer.py
      chunking.py
      extractor.py
      graph_store.py
      ingest.py
      retrieve.py
      utils.py
      vector_store.py
  langgraph/
    langchain_exp1.py
    langgraph_test1.py
    llm_lanchain.ipynb
    notes.md
    template_langgraph.py
    langgraph_learn/
      *.ipynb
      HITL.py
    langsmith/
      langsmith.ipynb
```

## Prerequisites

- Python 3.10+
- Git
- Neo4j (AuraDB or local Neo4j instance) for `graph_rag`
- OpenAI API key for embeddings/chat used in `graph_rag` and some notebooks
- LangSmith key for tracing notebooks (optional)

## Environment Setup

This repo uses `.env` files locally and `.env.example` templates in git.

Never commit real keys.

### 1) Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies for Graph RAG

```powershell
cd graph_rag
pip install -r requirements.txt
```

### 3) Configure environment variables

Copy from example templates and fill your real values locally:

- root template: `.env.example`
- Graph RAG template: `graph_rag/.env.example`
- LangGraph template: `langgraph/.env.example`
- LangGraph learn template: `langgraph/langgraph_learn/.env.example`
- LangSmith template: `langgraph/langsmith/.env.example`

Suggested workflow:

```powershell
copy graph_rag\.env.example graph_rag\.env
copy langgraph\.env.example langgraph\.env
copy langgraph\langgraph_learn\.env.example langgraph\langgraph_learn\.env
copy langgraph\langsmith\.env.example langgraph\langsmith\.env
```

## Graph RAG Project (`graph_rag`)

### What it does

1. Loads `.txt` documents from `graph_rag/data/`
2. Chunks text
3. Extracts triples using an LLM
4. Stores graph triples in Neo4j
5. Creates vector embeddings and stores in FAISS
6. At query time, retrieves from both graph and vector stores
7. Generates final answer from merged context

### Required env vars (`graph_rag/.env`)

- `OPENAI_API_KEY`
- `NEO4J_URI`
- `NEO4J_USER`
- `NEO4J_PASSWORD`

Optional:
- `OPENAI_CHAT_MODEL` (default: `gpt-4o-mini`)
- `OPENAI_EMBED_MODEL` (default: `text-embedding-3-small`)

### Build index and graph

From `graph_rag/`:

```powershell
python app.py --mode build
```

### Run query

From `graph_rag/`:

```powershell
python app.py --mode query --query "What is this project about?"
```

### Test Neo4j connectivity helper

```powershell
python test.py
```

## LangGraph Area (`langgraph`)

This folder is for learning and experimentation:

- `langchain_exp1.py`: basic agent example
- `langgraph_test1.py`: tool-calling graph flow with conditional routing
- `template_langgraph.py`: reusable starter template for graph-based agents
- `llm_lanchain.ipynb` and `langgraph_learn/*.ipynb`: notebook experiments
- `langsmith/langsmith.ipynb`: tracing and LangSmith usage exploration

Run scripts from `langgraph/` after setting `.env`:

```powershell
python langchain_exp1.py
python langgraph_test1.py
python template_langgraph.py
```

## Notebooks

- Open notebooks in VS Code/Jupyter
- Select the correct Python kernel/venv
- Ensure matching `.env` exists for notebook location
- Re-run all cells after changing environment variables

## Security and Secrets

This repository has GitHub push protection enabled.

Rules to follow:
- Keep real secrets only in `.env` (ignored by git)
- Commit only placeholder values in `.env.example`
- Never hardcode API keys in `.py` files or notebooks
- If a key is exposed, rotate it immediately

If push is blocked with `GH013`:
1. Remove secrets from tracked files and notebook outputs
2. Amend or rewrite affected commit
3. Push again

## Common Commands

From repo root:

```powershell
git status --short
git add .
git commit -m "your message"
git push origin main
```

Scan tracked files for obvious secret patterns:

```powershell
git grep -n -I -E "sk-proj-|lsv2_pt_|sk-ant-api"
```

## Troubleshooting

- `ModuleNotFoundError`: install dependencies in active venv
- Neo4j connection fails: verify `NEO4J_URI`, username, password, network access
- FAISS index issues: rebuild with `python app.py --mode build`
- Notebook errors after key changes: restart kernel and rerun cells

## Notes

- Some content is exploratory and notebook-first.
- File names currently preserve original naming (for example `knownledge_graph.ipynb`).
- Consider adding per-project `requirements.txt` in `langgraph/` if scripts become productionized.

## License

No license file is currently present.
If you plan to share publicly, add a license (for example MIT) explicitly.
