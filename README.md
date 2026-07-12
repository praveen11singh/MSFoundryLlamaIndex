# MSFoundryllamaIndex

A small Microsoft Foundry and LlamaIndex integration example.

## Overview

This repository loads documents from `./data`, builds a vector index with LlamaIndex,
and queries an Azure Foundry model for answers.

## Files

- `foundry_llama_index.py` — entrypoint script
- `config.py` — environment and credential configuration
- `models.py` — LlamaIndex model setup for Azure Foundry
- `document_loader.py` — document ingestion from text and PDF files
- `indexer.py` — index building and query engine creation
- `foundry_project.py` — Foundry project client helper
- `requirements.txt` — Python dependencies

## Setup

1. Create a Python virtual environment and activate it.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file with these values:

```text
FOUNDRY_PROJECT_ENDPOINT=https://<your-resource>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_API_KEY=<your-api-key>
FOUNDRY_INFERENCE_ENDPOINT=https://<your-resource>.services.ai.azure.com/models
CHAT_DEPLOYMENT_NAME=gpt-4o
EMBEDDING_DEPLOYMENT_NAME=text-embedding-3-large
DATA_DIR=./data
```

## Run

```bash
python foundry_llama_index.py
```

## Notes

- Use `DATA_DIR` to point to a folder containing `.txt`, `.md`, or `.pdf` files.
- PDF parsing requires `PyMuPDF` (`fitz`).
