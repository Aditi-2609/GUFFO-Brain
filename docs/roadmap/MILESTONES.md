# GUFFO-Brain
## Development Milestones

This document defines the phased development roadmap for GUFFO-Brain.

The milestones follow the product development phases established in the project roadmap.

## M0: Requirements, Data Contracts and Local Prototype

Objective: Establish the complete development foundation.

Deliverables:
- Repository structure and development conventions.
- Backend application using FastAPI.
- Frontend application shell using Next.js and TypeScript.
- PostgreSQL database connectivity.
- Initial conversation and message data models.
- Initial API and event contracts.
- Basic deterministic request lifecycle.
- Structured application logging.
- Unit and integration test foundation.
- Docker-based local development environment.
- Initial architecture and development documentation.

Exit criteria:
- Backend starts successfully.
- Frontend starts successfully.
- PostgreSQL connectivity is verified.
- Basic API health checks pass.
- Initial conversation and message persistence works.
- Tests pass.
- Local development setup is documented.

## M1: Foundational Multi-Agent Architecture

Objective: Establish deterministic orchestration and agent routing.

Deliverables:
- Workflow state definitions.
- Explicit state transitions.
- Request triage and classification.
- Agent registry.
- Agent interface contracts.
- General support agent foundation.
- Execution limits and failure handling.
- Routing and orchestration tests.

Exit criteria:
- Incoming requests can be classified and routed.
- Workflow transitions are deterministic.
- Invalid transitions are rejected.
- Agent execution is controlled by application logic.

## M2: Enterprise Tools and Business Workflows

Objective: Enable secure execution of business operations.

Deliverables:
- Tool registry.
- Tool adapter interfaces.
- Billing workflow.
- Refund workflow.
- Order-related operations.
- Input schema validation.
- Authorization and policy checks.
- Idempotency and duplicate protection.
- Tool execution audit records.
- Failure and retry handling.

Exit criteria:
- Approved business operations can execute through controlled adapters.
- Unauthorized operations are rejected.
- Duplicate operations are safely handled.
- Tool execution is auditable.

## M3: Enterprise RAG and Knowledge Retrieval

Objective: Enable reliable retrieval from enterprise knowledge sources.

Deliverables:
- Document ingestion pipeline.
- Document parsing.
- Section-aware chunking.
- Metadata management.
- Embedding generation.
- PostgreSQL and pgvector integration.
- Hybrid keyword and vector retrieval.
- Retrieval evaluation.
- Source attribution.

Exit criteria:
- Documents can be ingested and indexed.
- Relevant knowledge can be retrieved.
- Responses can reference supporting sources.
- Retrieval quality can be evaluated.

## M4: Multimodal Vision

Objective: Support image-based customer interactions.

Deliverables:
- Image upload and validation.
- Safe image processing.
- Visual information extraction.
- Diagnostic and vision workflow.
- Integration with relevant support agents.
- Image-processing tests.

Exit criteria:
- Supported image inputs can be processed.
- Visual results can be connected to appropriate workflows.
- Invalid or unsafe inputs are handled appropriately.

## M5: Voice Interaction

Objective: Introduce low-latency voice capabilities.

Deliverables:
- Speech-to-text integration.
- Text-to-speech integration.
- Voice session management.
- Streaming interaction support.
- Voice error handling.
- Voice workflow integration.

Exit criteria:
- Voice sessions can be initiated and managed.
- Speech can be converted into supported requests.
- Responses can be delivered through voice.
- Failures have controlled fallback behaviour.

## M6: Messaging Integrations

Objective: Expand platform communication channels.

Deliverables:
- WhatsApp integration.
- SMS integration.
- Webhook verification.
- Provider payload normalization.
- Event deduplication.
- Asynchronous message processing.
- Message delivery status tracking.

Exit criteria:
- Supported messaging providers can exchange messages with the platform.
- Incoming events are verified and deduplicated.
- Message execution and delivery status are tracked.

## M7: Production Safety, Evaluation and Observability

Objective: Establish production-grade operational controls.

Deliverables:
- Inbound and outbound guardrails.
- Tool execution safety controls.
- Prompt-injection protections.
- Structured logs and distributed tracing.
- Workflow and tool audit history.
- Evaluation datasets and test pipelines.
- Human escalation workflows.
- Error monitoring.
- Cost, latency and quality metrics.

Exit criteria:
- Critical operations are traceable.
- Safety controls are enforced.
- Evaluation results are measurable.
- Human escalation works for defined scenarios.
- Failures are observable and diagnosable.

## M8: Configuration Dashboard and Enterprise Control Plane

Objective: Provide operators with centralized platform management.

Deliverables:
- Operator dashboard.
- Workflow configuration.
- Agent and prompt configuration.
- Policy and rule management.
- Knowledge-source management.
- Tool registry and permission management.
- Trace exploration.
- Evaluation dashboards.
- Human escalation queue.
- Configuration history and audit visibility.

Exit criteria:
- Authorized operators can manage supported configurations.
- Configuration changes are validated and recorded.
- Operational information is accessible through the dashboard.

## M9: Production Scale, Reliability and Continuous Improvement

Objective: Prepare the platform for enterprise deployment and sustained operation.

Deliverables:
- Cloud deployment architecture.
- Self-hosted deployment architecture.
- Container orchestration where required.
- Scaling and workload management.
- Queue-based processing where required.
- Circuit breakers and failure isolation.
- Backup and recovery procedures.
- Deployment and rollback processes.
- Performance and load testing.
- Security validation.
- Continuous evaluation and improvement.

Exit criteria:
- Both deployment models are documented and validated.
- The platform can handle tested workloads reliably.
- Recovery and rollback procedures are verified.
- Operational and security requirements are evaluated.

## Development Principle

Milestones should be completed in dependency order.

A milestone is not considered complete merely because its code exists. Its deliverables must be implemented, tested, documented and verified against its exit criteria.

The language model may interpret requests and propose actions, but deterministic application code remains responsible for validation, authorization, policy enforcement and execution.
