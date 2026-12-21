# GUFFO-Brain
## Development and Contribution Guidelines

## 1. Purpose

This document defines the development workflow and contribution standards for GUFFO-Brain.

It applies to all contributors working on the project.

## 2. Team Responsibilities

### Sumeet — Backend and AI Engineering

Primary responsibilities:
- Backend architecture.
- FastAPI development.
- Database design and implementation.
- API development.
- Channel gateway.
- Workflow orchestration.
- Agent architecture.
- RAG and knowledge retrieval.
- Tool execution and guardrails.
- Backend testing.

### Aditi — Frontend Engineering

Primary responsibilities:
- Frontend architecture.
- Next.js and TypeScript development.
- Dashboard interface.
- Conversation management interface.
- API integration.
- Configuration and monitoring interfaces.
- Frontend testing.

### Joint Responsibilities

- Architecture decisions.
- Shared API and event contracts.
- Security reviews.
- Integration testing.
- Documentation.
- Deployment.
- Code reviews.

## 3. Git Branching Strategy

The main branch is the stable integration branch.

Feature development must happen in separate branches.

Branch naming conventions:

- feat/feature-name
- fix/issue-name
- docs/document-name
- test/test-name
- refactor/component-name

Examples:

- feat/conversation-api
- feat/dashboard-overview
- fix/database-connection
- docs/api-contracts

## 4. Development Workflow

1. Fetch the latest repository changes.
2. Switch to the main branch.
3. Pull the latest changes.
4. Create a feature branch.
5. Implement the assigned task.
6. Run relevant tests.
7. Review the changes locally.
8. Commit the changes with a meaningful message.
9. Push the feature branch to the appropriate repository.
10. Open a pull request targeting main.
11. Request review from the other developer when shared components are affected.
12. Merge after approval and successful checks.

## 5. Commit Message Convention

Use clear and consistent commit prefixes.

- feat: New functionality.
- fix: Bug fix.
- docs: Documentation changes.
- test: Test additions or updates.
- refactor: Code restructuring.
- chore: Maintenance tasks.
- ci: CI/CD changes.

Examples:

feat: add conversation creation endpoint

fix: handle database connection failure

docs: define initial API contracts

test: add conversation service tests

## 6. Code Quality Standards

- Follow consistent naming conventions.
- Keep modules focused on one responsibility.
- Avoid unnecessary duplication.
- Validate external inputs.
- Handle errors explicitly.
- Keep secrets outside source control.
- Document non-obvious architectural decisions.
- Add tests for important business logic.
- Avoid unnecessary dependencies.

## 7. Backend Standards

- Use Python with FastAPI.
- Use type hints.
- Validate API inputs and outputs.
- Keep business logic outside route handlers.
- Use database migrations for schema changes.
- Keep external integrations behind adapters.
- Test business logic independently.

## 8. Frontend Standards

- Use Next.js and TypeScript.
- Prefer reusable components.
- Define shared API types.
- Handle loading, success and error states.
- Avoid embedding backend business rules in UI components.
- Keep API integration code organized.
- Test important user interactions.

## 9. Shared Contract Changes

Changes to shared contracts require coordination.

Before changing:
- API request structures.
- API response structures.
- Database relationships.
- Shared event schemas.
- Authentication behaviour.

The responsible developer must communicate the proposed change and obtain agreement from the other developer.

## 10. Testing Expectations

Before opening a pull request:
- Run relevant unit tests.
- Run relevant integration tests.
- Check formatting and linting.
- Verify application startup where applicable.
- Review the Git diff.
- Confirm no secrets or local environment files are included.

## 11. Repository Synchronization

The project uses two peer GitHub repositories.

- Sumeet repository: Sumeet0905/GUFFO-Brain
- Aditi repository: Aditi-2609/GUFFO-Brain

The main branch is synchronized between the peer repositories using the existing GitHub Actions workflow.

Rules:
- Do not force-push main.
- Do not independently rewrite shared history.
- Do not modify the synchronization workflow without coordination.
- Use feature branches for normal development.
- Verify synchronization after changes are merged into main.

## 12. Definition of Done

A task is complete only when:
- Implementation meets its acceptance criteria.
- Relevant tests pass.
- Code has been reviewed.
- Documentation is updated where necessary.
- Changes are committed and pushed.
- The pull request is merged through the agreed workflow.
