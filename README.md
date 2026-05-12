# Sahayak

Sahayak is an enterprise AI assistant that combines Retrieval-Augmented Generation (RAG), lightweight agent routing, and Redis-backed session memory. It answers questions from enterprise documents with page-level citations and can generate structured JSON actions for workflow automation.

## Features

- Citation-grounded document question answering
- Intent routing for information queries and action commands
- Hallucination guardrails for out-of-context questions
- Structured JSON output for enterprise workflows
- Redis-backed short-term conversation memory
- Streamlit interface for local demos
- ChromaDB vector retrieval over uploaded enterprise documents

## Screenshots

### Strategy Analysis

![AI strategy analysis](assets/screenshots/ai-strategy-analysis.png)

### Follow-up Memory

![Follow-up memory](assets/screenshots/followup-memory.png)

### Action JSON Output

![Action JSON output](assets/screenshots/action-json-output.png)

## Tech Stack

- Python
- Streamlit
- PyPDF
- LangChain text splitters
- ChromaDB
- sentence-transformers/all-MiniLM-L6-v2
- Hugging Face Inference API with Qwen/Qwen2.5-7B-Instruct
- Redis

## Project Structure

```text
Sahayak/
|-- actions/          # Action prompts and JSON handlers
|-- agent/            # Intent router and orchestration controller
|-- assets/           # README screenshots and static assets
|-- data/             # Source documents for retrieval
|-- ingestion/        # PDF loading and text chunking
|-- memory/           # Redis session memory integration
|-- rag/              # Prompting, LLM client, vector store, and RAG pipeline
|-- app.py            # Streamlit application
|-- requirements.txt  # Python dependencies
|-- .env.example      # Example environment variables
|-- .gitignore        # Local files excluded from git
`-- README.md
```

## Architecture

```text
User query
   |
   v
Streamlit UI
   |
   v
Intent Router
   |-------------------------|
   v                         v
Information Query        Action Command
   |                         |
   v                         v
RAG Pipeline             JSON Action Prompt
   |                         |
   v                         v
ChromaDB Retrieval       Hugging Face LLM
   |                         |
   |-----------|-------------|
               v
        Final response
               |
               v
      Redis session memory
```

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

On macOS or Linux:

```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a local `.env` file from the example:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

4. Fill in your Hugging Face token and Redis settings in `.env`.

5. Run the app:

```bash
streamlit run app.py
```

## Environment Variables

```env
HF_TOKEN=your_huggingface_token
REDIS_URL=redis://localhost:6379
REDIS_HOST=localhost
REDIS_PORT=6379
```

`REDIS_URL` is preferred when provided. `REDIS_HOST` and `REDIS_PORT` are used as a fallback for local Redis.

## How It Works

1. The user submits a query in the Streamlit app.
2. The intent router classifies it as either an information query or an action command.
3. Redis retrieves recent session history for conversational context.
4. For document questions, the RAG pipeline retrieves relevant chunks from ChromaDB.
5. The Hugging Face LLM generates either a citation-grounded answer or structured JSON action output.
6. The interaction is saved back to Redis for follow-up queries.

## Example Queries

Document questions:

```text
What are the key risks mentioned in the report?
What initiatives are mentioned for digital transformation?
```

Action commands:

```text
Schedule a meeting with HR tomorrow at 3 PM.
Create an IT ticket for a laptop that is not turning on, high priority.
```

Guardrail example:

```text
Who is the CEO of Google?
```

## Example Output

Citation answer:

```text
The report identifies key risks including global economic uncertainty and market volatility, discussed on pages 45 and 46.
```

Action JSON:

```json
{
  "action": "create_it_ticket",
  "issue": "Laptop not turning on",
  "priority": "High"
}
```

## Roadmap

- Add TTL controls for memory expiration
- Separate short-term and long-term memory
- Add semantic memory retrieval
- Add monitoring and evaluation dashboards

## Notes

This repository intentionally excludes local virtual environments, `.env` files, Chroma databases, Streamlit runtime files, caches, and generated artifacts.
