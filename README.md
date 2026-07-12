# MSFoundryLlamaIndex

A small integration example showing how to build a Retrieval-Augmented Generation (RAG) pipeline with **[LlamaIndex](https://www.llamaindex.ai/)** on top of **Microsoft Foundry** (formerly Azure AI Foundry) model deployments.

It loads documents from a local folder, builds a vector index using a Foundry-hosted embedding model, and answers questions using a Foundry-hosted chat model.

## Overview

This repository loads documents from `./data`, builds a vector index with LlamaIndex, and queries a Microsoft Foundry model deployment for answers.

## Files

| File | Purpose |
|---|---|
| `foundry_llama_index.py` | Entrypoint script — wires everything together and runs a sample query |
| `config.py` | Environment variable and credential configuration |
| `models.py` | LlamaIndex LLM / embedding model setup for Foundry |
| `document_loader.py` | Document ingestion from text, markdown, and PDF files |
| `indexer.py` | Vector index building and query engine creation |
| `foundry_project.py` | Microsoft Foundry project client helper |
| `requirements.txt` | Python dependencies |
| `data/` | Put your source documents here (`.txt`, `.md`, `.pdf`) |
| `tests/` | Test suite |

## Prerequisites

- Python 3.10+
- A Microsoft Foundry project ([ai.azure.com](https://ai.azure.com)) with:
  - A chat model deployment (e.g. `gpt-4o`)
  - An embedding model deployment (e.g. `text-embedding-3-large`)
- An API key for your Foundry deployment (**Foundry portal → Models + endpoints → select deployment → copy key**)

> **Note on authentication:** many serverless / Models-as-a-Service deployments in the Foundry catalog (third-party models especially) only support **API key** authentication, not Microsoft Entra ID — even if the resource itself has Entra ID enabled. This project uses key-based auth for that reason. If you switch to a deployment that does support Entra ID, you can swap `FOUNDRY_API_KEY` for a `DefaultAzureCredential`-based flow instead, but be aware the token audience needs to be `https://cognitiveservices.azure.com/.default` (not `https://ai.azure.com`), since that latter scope is for the project-management plane, not model inference.

## Setup

1. Create a Python virtual environment and activate it:

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root with these values:

   ```env
   FOUNDRY_PROJECT_ENDPOINT=https://<your-resource>.services.ai.azure.com/api/projects/<project-name>
   FOUNDRY_INFERENCE_ENDPOINT=https://<your-resource>.services.ai.azure.com/models
   FOUNDRY_API_KEY=<your-api-key>
   CHAT_DEPLOYMENT_NAME=gpt-4o
   EMBEDDING_DEPLOYMENT_NAME=text-embedding-3-large
   DATA_DIR=./data
   ```

   > `FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_INFERENCE_ENDPOINT` are **different** endpoints on the same resource — the first ends in `/api/projects/<name>` (project management), the second ends in `/models` (model inference). Mixing these up produces confusing `Unauthorized` errors with the wrong audience.

4. Drop your source documents (`.txt`, `.md`, `.pdf`) into `./data` (or whatever folder `DATA_DIR` points to).

## Run

```bash
python foundry_llama_index.py
```

This will:
1. Load and chunk documents from `DATA_DIR`
2. Embed them using your Foundry embedding deployment
3. Build an in-memory vector index
4. Run a sample query against your Foundry chat deployment and print the answer plus retrieved source chunks

## Configuration reference

| Variable | Description |
|---|---|
| `FOUNDRY_PROJECT_ENDPOINT` | Project management endpoint, ends in `/api/projects/<project-name>` |
| `FOUNDRY_INFERENCE_ENDPOINT` | Model inference endpoint, ends in `/models` |
| `FOUNDRY_API_KEY` | API key for your Foundry deployment |
| `CHAT_DEPLOYMENT_NAME` | Name of your chat/completions model deployment |
| `EMBEDDING_DEPLOYMENT_NAME` | Name of your embedding model deployment |
| `DATA_DIR` | Local folder containing source documents (default `./data`) |

## Notes & known gotchas

- **PDF parsing requires `PyMuPDF` (`fitz`)** — install with `pip install pymupdf`. The default `pypdf`-based reader can fail to decompress content streams on some PDFs, producing garbled output full of raw PDF internals (`/FlateDecode`, `endstream`, `endobj`, etc.) instead of real text. If your retrieved source chunks look like binary noise rather than readable text, this is the cause — `document_loader.py` uses PyMuPDF specifically to avoid it.
- **Scanned/image-only PDFs have no text layer at all.** If PyMuPDF extraction comes back empty, your PDF is likely scanned images rather than real text, and needs an OCR pass first (e.g. `ocrmypdf input.pdf output.pdf`) before it can be indexed.
- **Some model deployments reject non-default sampling parameters.** Certain deployments (particularly reasoning-style models) only accept the default `temperature` (`1`) and will raise `Unsupported value: 'temperature' does not support ... with this model` if you pass anything else. `models.py` sets `temperature=1` for this reason — remove or adjust it if your deployment supports custom values.
- **Environment variables only persist per terminal session** unless set permanently. If you get `KeyError` on any of the `FOUNDRY_*` variables, re-set them in your current shell, or set them permanently via System Properties (Windows) / your shell profile (macOS/Linux).

## Troubleshooting authentication errors

| Symptom | Likely cause | Fix |
|---|---|---|
| `Unauthorized... audience is incorrect (https://ai.azure.com)` | Pointed at the project endpoint instead of the inference endpoint | Use the `/models` endpoint for `FOUNDRY_INFERENCE_ENDPOINT` |
| `Unauthorized... audience is incorrect (https://cognitiveservices.azure.com)` with Entra ID | Missing `credential_scopes`, missing RBAC role, or deployment doesn't support Entra ID at all | Verify RBAC role on the exact resource; otherwise switch to API key auth |
| Works with API key but not with `DefaultAzureCredential` | Deployment doesn't support Entra ID auth (common for third-party MaaS models) | Use API key auth, as this project does |
| `KeyError: 'FOUNDRY_PROJECT_ENDPOINT'` | Environment variable not set in the current terminal session | Re-export the variable, or set it permanently |

## License

No license specified.
