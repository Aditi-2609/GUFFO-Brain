# GUFFO-Brain
## Initial API Contracts

## 1. Purpose

This document defines the initial HTTP API contracts for M0.

The backend will expose versioned REST APIs using FastAPI.

Base URL (local development):
http://localhost:8000/api/v1

All API request and response bodies use JSON unless otherwise specified.

## 2. API Design Principles

- Use resource-oriented endpoint names.
- Use consistent response structures.
- Validate all incoming request data.
- Use appropriate HTTP status codes.
- Use UUIDs for resource identifiers.
- Include timestamps in ISO 8601 format.
- Keep channel-specific payloads outside the core conversation contract.
- Do not expose internal secrets or sensitive execution information.

## 3. Health Endpoints

### GET /health

Purpose: Check whether the backend application is running.

Successful response: 200 OK

{
  "status": "ok",
  "service": "guffo-brain-backend"
}

### GET /health/db

Purpose: Check database connectivity.

Successful response: 200 OK

{
  "status": "ok",
  "database": "connected"
}

Database failure response: 503 Service Unavailable.

## 4. Conversation Endpoints

### POST /conversations

Purpose: Create a conversation.

Request:

{
  "customer_id": "UUID",
  "channel": "web",
  "subject": "Order enquiry"
}

Successful response: 201 Created

{
  "id": "UUID",
  "customer_id": "UUID",
  "channel": "web",
  "status": "open",
  "subject": "Order enquiry",
  "created_at": "ISO-8601 timestamp"
}

### GET /conversations/{conversation_id}

Purpose: Retrieve a conversation.

Successful response: 200 OK

{
  "id": "UUID",
  "customer_id": "UUID",
  "channel": "web",
  "status": "open",
  "subject": "Order enquiry",
  "created_at": "ISO-8601 timestamp",
  "updated_at": "ISO-8601 timestamp"
}

### GET /conversations

Purpose: List conversations.

Initial query parameters:
- status: Optional conversation status.
- customer_id: Optional customer UUID.
- limit: Maximum number of records.
- offset: Pagination offset.

Successful response: 200 OK

{
  "items": [],
  "total": 0,
  "limit": 20,
  "offset": 0
}

## 5. Message Endpoints

### POST /conversations/{conversation_id}/messages

Purpose: Add an inbound message to a conversation and initiate the M0 request lifecycle.

Request:

{
  "content": "Where is my order?",
  "message_type": "text",
  "metadata": {}
}

Successful response: 201 Created

{
  "id": "UUID",
  "conversation_id": "UUID",
  "direction": "inbound",
  "content": "Where is my order?",
  "message_type": "text",
  "created_at": "ISO-8601 timestamp"
}

The initial M0 lifecycle may return a controlled placeholder response until orchestration and agent capabilities are implemented.

### GET /conversations/{conversation_id}/messages

Purpose: Retrieve conversation messages.

Successful response: 200 OK

{
  "items": [],
  "total": 0
}

## 6. Initial Channel Values

The channel field should support these planned values:

- web
- api
- whatsapp
- sms
- voice

M0 will establish the common channel contract. Full provider integrations will be implemented in later milestones.

## 7. Error Response Structure

Errors should use a consistent response structure.

Example:

{
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "message": "The requested conversation was not found",
    "details": {}
  }
}

Expected HTTP status codes include:

- 400: Invalid request.
- 401: Authentication required.
- 403: Permission denied.
- 404: Resource not found.
- 409: Resource conflict.
- 422: Request validation failure.
- 429: Rate limit exceeded.
- 500: Internal server error.
- 503: Service unavailable.

## 8. API and Frontend Integration Rules

- Frontend and backend must use the same field names.
- UUIDs must be represented as strings in JSON.
- Timestamps must use ISO 8601 format.
- Optional fields must be documented.
- Pagination must use consistent conventions.
- API changes must be communicated and reviewed.
- OpenAPI documentation should remain available from FastAPI.

## 9. M0 Implementation Boundaries

M0 includes:
- Health endpoints.
- Database health endpoint.
- Conversation creation and retrieval.
- Conversation listing.
- Message creation and retrieval.
- Initial normalized channel field.
- Standard error responses.

Authentication, external provider webhooks, advanced orchestration and production integrations will be expanded in later milestones.

## 10. Contract Ownership

Backend owner:
Sumeet — API implementation, validation, database integration and backend tests.

Frontend owner:
Aditi — frontend API integration, TypeScript interfaces and UI behaviour.

Joint responsibility:
Both developers must review changes to shared API contracts before implementation.
