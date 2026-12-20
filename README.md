# Nutrition AI Assistant

A production-oriented AI application that combines OpenAI Agents, retrieval-augmented generation, a local ChromaDB knowledge base, Chainlit authentication, and a Next.js ChatKit interface.

## Project Highlights

- Tool-calling OpenAI agent for nutrition questions
- Local vector retrieval with ChromaDB
- Persistent conversation sessions
- Chainlit password authentication
- Hosted workflow interface using OpenAI ChatKit
- Configurable environment and collection paths
- Portfolio-focused setup and deployment documentation

## Architecture

```text
User
  │
  ├── Chainlit application (app.py)
  │     └── OpenAI Agents SDK
  │           └── ChromaDB calorie lookup tool
  │
  └── Next.js ChatKit application (chatkit/)
        └── OpenAI hosted workflow session endpoint
```

## Repository Structure

```text
app.py                         Canonical Chainlit application
src/nutrition_ai/              Agent, configuration, and retrieval code
chatkit/                       Next.js ChatKit interface
chroma/                        Local persisted nutrition vector database
data/                          Source nutrition datasets
tests/                         Automated Python tests
pyproject.toml                 Python package configuration
requirements.txt               Direct application dependencies
```

## Prerequisites

- Python 3.13
- Node.js 20 or newer
- npm
- OpenAI API key
- Published ChatKit workflow ID for the web interface

## Python Setup

```powershell
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
python -m pip install -e ".[dev]"
```

Copy `.env.template` to `.env` and configure it:

```dotenv
OPENAI_API_KEY=your-openai-api-key
OPENAI_DEFAULT_MODEL=gpt-4.1-mini
CHAINLIT_AUTH_SECRET=generate-with-chainlit-create-secret
CHAINLIT_USERNAME=your-username
CHAINLIT_PASSWORD=your-password
CHROMA_PATH=chroma
CHROMA_COLLECTION=nutrition_db
```

Generate a Chainlit authentication secret:

```powershell
chainlit create-secret
```

Run the application:

```powershell
chainlit run app.py --host 0.0.0.0 --port 10000
```

Open `http://localhost:10000`.

## Web Interface Setup

```powershell
cd chatkit
npm install
```

Copy `chatkit/.env.example` to `chatkit/.env.local` and set:

```dotenv
OPENAI_API_KEY=your-openai-api-key
NEXT_PUBLIC_CHATKIT_WORKFLOW_ID=your-published-workflow-id
```

Start the interface:

```powershell
npm run dev
```

Open `http://localhost:3000`.

## Testing

```powershell
pytest -q
ruff check src tests app.py
cd chatkit
npm run lint
npm run build
```

## Security

- Never commit `.env`, `.env.local`, API keys, or authentication secrets.
- Revoke credentials immediately if they are exposed.
- Use separate credentials for development and production.
- Deploy behind HTTPS and replace the demo credential authentication with an identity provider for public use.

## RAG Data

The application uses the persisted ChromaDB collection under `chroma/`. The source calorie datasets are available under `data/`.

## Disclaimer

This project provides general informational nutrition data and is not a substitute for professional medical or dietetic advice.
