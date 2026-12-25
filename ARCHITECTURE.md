# Architecture
Browser -> /api/chat (SSE) -> agent -> tool functions <- /mcp <- external assistants. One process, SQLite.

- **Confirmation id in code:** a model can be tricked or wrong. The id is bound to user and exact cart, expires in 5 minutes and is single use. Genie also requires a "yes" in a later turn, and a second yes above Rs 2000. External MCP clients are asked to do the same by the tool description; the server enforces the id and the `confirm_high_value` flag.
- **Guardrails:** diet and allergens are checked at search, add, preview and place.
- **Injection:** restaurant descriptions are never returned by any tool.
- **Ask or act:** the prompt asks one question when the request is vague; safety never depends on it.
- **Simulator:** status is derived from elapsed time (`STEP_SECONDS`).
- **ETA:** prep minutes + straight-line distance at 20 km/h.
