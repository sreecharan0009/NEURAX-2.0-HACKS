# Backend (FastAPI)

## Implemented Endpoints

- POST /register
- POST /login
- GET /accounts
- POST /analyze-account
- POST /analyze-opportunity
- POST /generate-email
- POST /generate-proposal
- POST /next-best-action
- POST /webhooks/n8n/customer-email
- GET /health

## Module Layout

- `app/api`: route handlers and dependencies
- `app/agents`: OpenClaw-style specialized AI agents + orchestrator
- `app/services`: Salesforce, LLM, email, and deal-intelligence services
- `app/db`: SQLAlchemy models and session management
- `app/schemas`: request/response contracts
- `app/prompts`: reusable system prompt templates

## Run

1. `pip install -r requirements.txt`
2. `cp .env.example .env`
3. `uvicorn app.main:app --reload`

## Notes

- Salesforce integration uses OAuth password flow and SOQL queries.
- CRM records are cached into local DB tables (`accounts`, `contacts`, `opportunities`, `activities`).
- Webhook endpoint supports n8n-driven email response automation.
- SMTP sending is enabled through environment variables.
