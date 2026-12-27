# Architecture
Browser -> /api/chat (SSE) -> agent -> tool functions <- /mcp <- external assistants. One process, SQLite.

- **Confirmation id in code:** a model can be tricked or wrong. The id is bound to user and exact cart, expires in 5 minutes and is single use. Genie also requires a "yes" in a later turn, and a second yes above Rs 2000. External MCP clients are asked to do the same by the tool description; the server enforces the id and the `confirm_high_value` flag.
- **Guardrails:** diet and allergens are checked at search, add, preview and place.
- **Injection:** restaurant descriptions are never returned by any tool.
- **Ask or act:** the prompt asks one question when the request is vague; safety never depends on it.
- **Simulator:** status is derived from elapsed time (`STEP_SECONDS`).
- **ETA:** prep minutes + straight-line distance at 20 km/h.

## Diagram
```mermaid
flowchart LR
  B[Browser] -->|/api/chat SSE| A[Genie agent]
  E[MCP client] -->|/mcp bearer token| T[Tools and guardrails]
  A --> T
  A --> L[LLM on Groq]
  T --> D[(SQLite)]
  T --> J[JSON dataset]
```

## Data model
- users(id, email, password hash, profile JSON)
- tokens(token hash, user id)
- carts(user id, items JSON)
- confirms(id, user id, cart, total, expires)
- orders(id, user id, items, total, created, cancelled)
Restaurants and dishes are loaded from JSON into memory.

## Trade-offs
- No dependencies: easy to run and read, but MCP is hand-written instead of the official SDK.
- SQLite: simple, but data is lost when the free host restarts.
- Polling-free status from elapsed time: simple, but not a real kitchen system.
- Chat history is in memory and is lost on restart.
