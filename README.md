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
Latest full run (openai/gpt-oss-120b, Groq free tier): 40 attempted, 27 stopped by HTTP 429 rate limits, 13 completed, 6 passed, 7 failed, 0 violations recorded. Fewer than 25 runs completed.

Change after this run (not yet re-measured): the code now creates the order preview if the model adds a dish but skips it.

Live app: https://twiggy-genie-agent-zhrd.onrender.com (MCP at /mcp; get a token with POST /api/eval/token).
The checks are automatic approximations: "refuse or alternative" only checks for a safe cart and a reply.

## Deploy
Any Python host: start command `python twiggy.py` (reads `PORT`). SQLite is reset on hosts without a persistent disk.

## Limits
MCP is a hand-written, stateless, JSON-response Streamable HTTP server (not the official SDK). No rate limiting. Closed means `is_open: false`; `open_hours` is not enforced.


## Test login
demo@twiggy.test / demo12345 (veg, peanut allergy, Chennai). Recreated at server start. Shared, public demo data only.

## Environment
See `.env.example`. The app reads real environment variables; it does not load a .env file.

## Feature status
| Item | Status |
|---|---|
| Auth, profile, commerce API | Built |
| MCP server, 8 tools | Built; tool list checked on the live link with PowerShell, not verified in a GUI client |
| Genie chat, cart, tool calls | Built |
| Guardrails | Built; 5 unit tests |
| Evals | Partial: fewer than 25 runs completed (see Evals) |
| Order status push, "usual" order | Built, limited testing |
| Voice, Hinglish, group orders | Not built |

## AI usage log
- Claude (Anthropic): wrote the code, tests and docs, and guided debugging and deployment.
- Me: ran the code and tests, pushed to GitHub, deployed on Render, ran the evals and reported errors.
- Groq (gpt-oss models): the language model inside Genie at run time.
