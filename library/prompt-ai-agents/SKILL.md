---
name: prompt-ai-agents
description: prompt engineering ai agents tool calling function calling rag mcp context engineering evals guardrails
---
# Prompt Ai Agents

## Workflow
1. Define task objective, constraints, and structured output schema.
2. design clear prompts, tools, and retrieval context.
3. test with representative and adversarial eval cases.
4. measure accuracy, latency, and cost.
5. iterate systematically.

## When to Use
- Designing prompts, MCP servers, tool-using AI agents, or RAG pipelines
- Debugging hallucination, brittle tool calls, or prompt-injection vulnerabilities

## Core Practices & Standards
- Separate trusted system instructions from untrusted user/web/document data to mitigate prompt injection.
- Give tools strict schemas, clear descriptions, and bounded permissions/confirmations for side effects.
- Build a small repeatable evaluation set before tuning prompts so improvements are measured, not guessed.

## Deliverables & Verification Checklist
- [ ] Structured outputs parse reliably across edge cases
- [ ] Prompt-injection and missing-context fallback behavior tested
- [ ] Token usage, latency, and eval pass rate recorded

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `mcp server ai agent skill`
- `prompt engineering rag evals skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.
