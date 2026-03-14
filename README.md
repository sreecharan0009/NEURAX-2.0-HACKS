# AI-Powered CRM Sales Assistant

Full-stack starter project for a Salesforce-connected AI sales assistant.

## Monorepo Structure

- `backend/`: FastAPI API + AI multi-agent layer + integration services
- `frontend/`: React + Tailwind dashboard scaffold
- `n8n/`: n8n workflow templates for automation
- `docs/`: architecture and design notes
- `infra/`: infrastructure and deployment artifacts

## Quick Start (Backend)

1. `cd backend`
2. `python -m venv .venv`
3. Activate your environment
4. `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and fill credentials
6. `uvicorn app.main:app --reload`

Open API docs: `http://127.0.0.1:8000/docs`

## Quick Start (Frontend)

1. `cd frontend`
2. `npm install`
3. `npm run dev`

Frontend URL: `http://127.0.0.1:5173`

## n8n Webhook Flow

- Endpoint: `POST /webhooks/n8n/customer-email`
- Header: `x-n8n-secret: <N8N_WEBHOOK_SECRET>`
- Purpose: Generate and send AI response emails from incoming customer events.
