# GUFFO-Brain
## Initial Database Data Model

## 1. Purpose

This document defines the initial relational data model for M0.

PostgreSQL is the primary relational database.

The initial model focuses on customer identity references, conversations and messages.

## 2. Initial Entities

### 2.1 Customers

Purpose: Represent customers interacting with the platform.

Fields:
- id: UUID, primary key.
- external_customer_id: Nullable external identifier.
- display_name: Nullable customer display name.
- email: Nullable email address.
- phone: Nullable phone number.
- created_at: Timestamp.
- updated_at: Timestamp.

### 2.2 Conversations

Purpose: Represent an interaction session between a customer and the platform.

Fields:
- id: UUID, primary key.
- customer_id: Foreign key referencing customers.id.
- channel: Communication channel.
- status: Current conversation status.
- subject: Nullable conversation subject.
- created_at: Timestamp.
- updated_at: Timestamp.
- closed_at: Nullable timestamp.

Initial statuses:
- open
- pending
- escalated
- closed

### 2.3 Messages

Purpose: Store individual inbound and outbound messages.

Fields:
- id: UUID, primary key.
- conversation_id: Foreign key referencing conversations.id.
- direction: Message direction.
- content: Message content.
- message_type: Message type.
- channel_message_id: Nullable provider message identifier.
- metadata: JSONB.
- created_at: Timestamp.

Initial directions:
- inbound
- outbound

Initial message types:
- text
- image
- audio
- file
- system

## 3. Entity Relationships

- One customer can have multiple conversations.
- One conversation belongs to one customer.
- One conversation can contain multiple messages.
- One message belongs to one conversation.

## 4. Relationship Overview

Customers (1) -------- (N) Conversations

Conversations (1) ---- (N) Messages

## 5. Data Integrity

The database must enforce:
- Primary key constraints.
- Foreign key constraints.
- Non-null constraints for required fields.
- Valid conversation status values.
- Valid message direction values.
- Valid message type values.

## 6. Indexing Strategy

Initial indexes:
- customers.external_customer_id
- conversations.customer_id
- conversations.status
- conversations.created_at
- messages.conversation_id
- messages.created_at
- messages.channel_message_id where appropriate.

## 7. Data Management Principles

- Use UUID identifiers for primary entities.
- Store timestamps consistently in UTC.
- Keep provider-specific information in metadata where appropriate.
- Avoid storing unnecessary sensitive customer information.
- Never store credentials or secrets in business tables.
- Use database migrations for schema changes.
- Maintain referential integrity.

## 8. Future Extensions

Later milestones may introduce:
- Workflow executions.
- Workflow events.
- Agent configurations.
- Tool definitions.
- Tool execution records.
- Knowledge documents.
- Knowledge chunks and embeddings.
- Audit events.
- Human escalation records.
- Evaluation datasets and results.

These future entities are intentionally excluded from the initial M0 database scope.
