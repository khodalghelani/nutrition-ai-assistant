# Development Guide

## Setup

1. Create an OpenAI API key.
2. Copy `.env.template` to `.env`.
3. Set the required credentials and database paths.
4. Install Python and Node.js dependencies.

## Chainlit Application

```powershell
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
chainlit run app.py --host 0.0.0.0 --port 10000
```

## Authentication

Generate a Chainlit secret:

```powershell
chainlit create-secret
```

Set these values in `.env`:

```dotenv
CHAINLIT_AUTH_SECRET=generated-secret
CHAINLIT_USERNAME=application-user
CHAINLIT_PASSWORD=strong-password
```

For public deployment, replace basic credential authentication with an OAuth or identity-provider integration.

## ChatKit Interface

```powershell
cd chatkit
npm install
npm run dev
```

Configure `chatkit/.env.local` using `chatkit/.env.example`.

## Data

- `chroma/` contains the persisted vector database.
- `data/calories.csv` contains source calorie records.
- `data/calorie_database.txt` contains the text nutrition database.
- `data/questions_output.txt` contains reference nutrition Q&A data.

## Validation

```powershell
pytest -q
ruff check src tests app.py
cd chatkit
npm run lint
npm run build
```

## Deployment Checklist

- Rotate and store secrets outside source control.
- Serve both interfaces over HTTPS.
- Configure health checks and application logging.
- Back up the ChromaDB directory.
- Add provider-level rate limits.
- Review model prompts and data for policy and safety requirements.
