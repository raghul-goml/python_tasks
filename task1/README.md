## AI Service Desk

FastAPI ticket management service with CRUD APIs, Pydantic validation, SQLAlchemy ORM integration, middleware, unit tests, and an AWS-backed ticket summarization endpoint.

### Features

- CRUD ticket APIs under `/tickets`
- Pydantic validation for create and update payloads
- SQLAlchemy async database access
- Response-time middleware
- Amazon Bedrock ticket summarization under `/ai/summarize`
- Deterministic fake AI mode for local development and tests

### Environment Variables

- `DATABASE_URL`
- `AWS_DEMO_MODE` defaults to `true`
- `AWS_REGION_NAME`
- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`
- `BEDROCK_MODEL_ID`

When `AWS_DEMO_MODE=true`, the AI route uses the local fake service and does not call AWS.

### Run

```bash
uvicorn app.main:app --reload
```

### API Endpoints

- `GET /health`
- `GET /tickets`
- `POST /tickets`
- `GET /tickets/{ticket_id}`
- `PUT /tickets/{ticket_id}`
- `DELETE /tickets/{ticket_id}`
- `POST /ai/summarize`

### Tests

```bash
pytest
```
