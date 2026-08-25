# DocMind

DocMind is a workspace-scoped document knowledge base. Upload plain-text, Markdown, or HTML documents, then ask grounded questions and inspect cited source excerpts. The browser uses Next.js BFF routes; FastAPI owns workspace authorization, ingestion, query streaming, conversation feedback, and usage aggregation.

## Stack

- Frontend: Next.js 14 App Router, TypeScript, React, CSS design tokens.
- Backend: Python 3.14, FastAPI, Pydantic v2.
- Local runtime: deterministic embedding/LLM providers and in-memory persistence, selected because no external service credentials were supplied.
- Production seams: `MONGODB_URI`, object storage, embedding, LLM, and JWT settings are documented in `backend/.env.example`.

## Run locally

Install backend dependencies in a sandbox venv:

```bash
cd backend
python3 -m venv --copies "$HOME/venvs/docmind"
"$HOME/venvs/docmind/bin/pip" install -r requirements.txt
"$HOME/venvs/docmind/bin/python" -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In a second terminal, run the frontend BFF:

```bash
cd frontend
npm install --no-bin-links
FASTAPI_INTERNAL_URL=http://127.0.0.1:8000 node node_modules/next/dist/bin/next dev --hostname 127.0.0.1 --port 3000
```

Open `http://127.0.0.1:3000/workspaces`. The local identity defaults to `demo-user`; production integrations should send a validated bearer identity through the BFF.

## Docker Compose

```bash
docker compose up --build
```

The frontend service reaches FastAPI at `http://backend:8000`, never browser-visible localhost.

## Verification

```bash
cd backend && PYTHONPATH=. "$HOME/venvs/docmind/bin/python" -m pytest -q
cd frontend && node node_modules/vitest/vitest.mjs run
cd frontend && NODE_ENV=production FASTAPI_INTERNAL_URL=http://backend:8000 node node_modules/next/dist/bin/next build
cd frontend && NODE_PATH="$PWD/node_modules" node node_modules/@playwright/test/cli.js test
```

`test_report.yaml` records the executed API, integration, component, build, and E2E results.

## License

Private and proprietary. All rights reserved.
