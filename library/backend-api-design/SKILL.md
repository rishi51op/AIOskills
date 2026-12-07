---
name: backend-api-design
description: backend api rest graphql websocket grpc openapi swagger jwt oauth2 rate limit pagination webhooks
---
# Backend Api Design

## Workflow
1. Define resources, schemas, and error contracts.
2. design authentication, authorization, and rate limits.
3. implement validation and idempotency.
4. document endpoints with OpenAPI.
5. test status codes and failure paths.

## When to Use
- Designing or implementing REST, GraphQL, or WebSocket backend APIs
- Standardizing authentication, pagination, error responses, and API versioning

## Core Practices & Standards
- Use consistent HTTP semantics, structured JSON error envelopes, and cursor/limit pagination on list endpoints.
- Validate all request bodies, query params, and headers against strict schemas at the boundary.
- Protect sensitive routes with least-privilege auth, rate limiting, and idempotency keys for mutating operations.

## Deliverables & Verification Checklist
- [ ] Happy-path, validation error (400/422), auth error (401/403), and rate-limit tests pass
- [ ] OpenAPI/schema contract matches live responses
- [ ] No sensitive stack traces or internal IDs leaked in production errors

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `rest api design openapi skill`
- `backend authentication architecture skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.
