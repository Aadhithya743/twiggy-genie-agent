# Twiggy Genie
Commerce backend, MCP server and ordering agent. Python 3.9+, no dependencies.

## Run
    python twiggy.py            # http://localhost:8000
    python -m unittest -v

Agent and evals need any OpenAI-compatible tool-calling model:

    export LLM_URL=https://openrouter.ai/api/v1/chat/completions
    export LLM_KEY=your_key LLM_MODEL=your_model

## Test token and MCP
    curl -X POST localhost:8000/api/eval/token -d '{"diet":"veg","allergens":["peanut"],"city":"Chennai","budget":500}'
    npx @modelcontextprotocol/inspector
In Inspector choose Streamable HTTP, URL `http://localhost:8000/mcp`, header `Authorization: Bearer <token>`.

## Evals
    python evals.py 40          # optional PRICE_IN, PRICE_OUT ($ per million tokens), PAUSE (seconds)
Results: **not yet run. Paste the real output here.**
The checks are automatic approximations: "refuse or alternative" only checks for a safe cart and a reply.

## Deploy
Any Python host: start command `python twiggy.py` (reads `PORT`). SQLite is reset on hosts without a persistent disk.

## Limits
MCP is a hand-written, stateless, JSON-response Streamable HTTP server (not the official SDK). No rate limiting. Closed means `is_open: false`; `open_hours` is not enforced.
