# GUFFO-Brain
## System Architecture

## 1. Architecture Overview

GUFFO-Brain follows a modular architecture with deterministic application-controlled orchestration.

The platform separates communication channels, API handling, business workflows, AI capabilities, data persistence and operational controls.

The architecture must support multiple communication channels and both cloud-hosted and self-hosted deployment.

## 2. High-Level Architecture

Customer Channels
- Web
- API
- WhatsApp
- SMS
- Voice

        |
        v

Channel Gateway
- Request validation
- Authentication
- Payload normalization
- Rate limiting

        |
        v

API Layer
- Conversation endpoints
- Message endpoints
- Health endpoints
- Webhook endpoints

        |
        v

Conversation and Workflow Management
- Conversation state
- Message history
- Workflow state
- Execution metadata

        |
        v

Deterministic Orchestrator
- Request classification
- Triage and routing
- Workflow transitions
- Execution limits
- Failure handling

        |
        v

Specialized Agents
- General Support Agent
- Billing Agent
- Refund Agent
- Diagnostic and Vision Agent

        |
        +--------------------+
        |                    |
        v                    v

Knowledge Retrieval       Secure Tool Execution
- Document retrieval      - Tool registry
- Vector search           - Schema validation
- Keyword search          - Authorization
- Source attribution      - Policy enforcement
                          - Idempotency
                          - Tool adapters

        |                    |
        +--------------------+
                 |
                 v

Response Processing
- Output validation
- Response guardrails
- Channel-specific formatting

                 |
                 v

Customer Response

## 3. Core Backend Components

### 3.1 API Layer

Responsibilities:
- Expose versioned HTTP APIs.
- Validate incoming requests.
- Coordinate application services.
- Return normalized responses.
- Provide health and readiness endpoints.

### 3.2 Channel Layer

Responsibilities:
- Receive channel-specific messages.
- Normalize provider payloads.
- Preserve channel metadata.
- Handle channel-specific authentication.
- Deliver outbound responses.

### 3.3 Conversation Domain

Responsibilities:
- Create conversations.
- Retrieve conversation history.
- Maintain conversation status.
- Associate messages with conversations.
- Maintain customer and channel associations.

### 3.4 Orchestration Layer

Responsibilities:
- Control workflow execution.
- Manage workflow states.
- Route requests.
- Coordinate agents and tools.
- Enforce execution boundaries.
- Handle retries and escalation.

### 3.5 Agent Layer

Responsibilities:
- Implement specialized operational capabilities.
- Follow defined agent interfaces.
- Operate within explicit permissions.
- Return structured results.
- Avoid direct unauthorized business-state changes.

### 3.6 Knowledge and RAG Layer

Responsibilities:
- Ingest enterprise documents.
- Parse and chunk content.
- Generate embeddings.
- Retrieve relevant information.
- Provide source attribution.

### 3.7 Tool Execution Layer

Responsibilities:
- Register available tools.
- Validate proposed actions.
- Enforce authorization and policies.
- Execute approved operations through adapters.
- Validate tool results.
- Record audit events.

### 3.8 Data Layer

Responsibilities:
- Persist conversations and messages.
- Store workflow execution information.
- Manage knowledge metadata.
- Store audit and operational records.
- Support database migrations.

## 4. Frontend Architecture

The frontend will use Next.js and TypeScript.

Planned modules:
- Dashboard overview.
- Conversation management.
- Agent management.
- Workflow configuration.
- Knowledge-source management.
- Tool and permission management.
- Human escalation queue.
- Execution traces.
- Evaluation and monitoring.
- Platform settings.

The frontend communicates with the backend through versioned API contracts.

## 5. Database Architecture

PostgreSQL is the primary relational database.

Initial entities:
- Customers
- Conversations
- Messages
- Workflow executions
- Workflow events
- Agent configurations
- Tool definitions
- Tool execution records
- Audit events

Future data capabilities:
- pgvector for semantic retrieval.
- Knowledge documents and chunks.
- Evaluation datasets and results.
- Configuration history.

## 6. Security Architecture

Security enforcement must remain application-controlled.

The platform will implement:
- Authentication.
- Role-based authorization where appropriate.
- Input validation.
- Request rate limits.
- Secret management.
- Tool permission checks.
- Policy enforcement.
- Idempotency controls.
- Audit logging.
- Prompt-injection protections.
- Data-access boundaries.

## 7. Observability Architecture

Operational visibility will include:
- Structured logs.
- Request identifiers.
- Conversation identifiers.
- Workflow execution identifiers.
- Tool execution records.
- Error tracking.
- Execution traces.
- Latency measurements.
- Cost and usage metrics.

## 8. Human Escalation Architecture

The orchestration layer can transfer a conversation to human operators when defined escalation conditions occur.

Escalation information should include:
- Conversation reference.
- Customer request context.
- Reason for escalation.
- Previous workflow state.
- Relevant tool execution history.
- Agent observations.
- Required operator action.

## 9. Deployment Architecture

### Cloud-hosted deployment

The platform will support centrally managed infrastructure and tenant-aware application operation.

### Self-hosted deployment

The platform will support deployment within an enterprise-controlled environment.

Both models should reuse the same core application architecture wherever practical.

## 10. Architectural Safety Principle

The model proposes.

The application validates.

The policy layer authorizes.

The tool adapter executes.

The audit layer records.

No language model may independently establish identity, permissions, policy or irreversible business state.
