# Decision Client

A small Python client for a hosted **LiquidAI/d1-2B** decision service, using the
native System One route (`POST /v1/systemone`).

It sends a short message and asks the model one `choice` question
("which department should handle this?"), then prints the answer and its confidence.

## Requirements

- Python 3.11+
- [`uv`](https://docs.astral.sh/uv/) (recommended)

## Setup

1. Create the environment and install dependencies:

   ```bash
   uv sync
   ```

2. Copy `.env.example` to `.env` and fill in your values:

   ```text
   DECISION_API_KEY=your-key-here
   DECISION_URL=http://your-gateway-host/v1/systemone
   ```

   > `.env` is gitignored and is never committed. `.env.example` is the template to copy.

## Run

```bash
uv run main.py
```

Expected output (abridged):

```text
HTTP 200
{
  "model": "d1-2B",
  "answers": {
    "team": {
      "type": "choice",
      "choice": "logistics",
      "confidence": 0.8...
    }
  },
  ...
}

department = logistics
confidence = 0.8...
```

## Configuration

Override these in `.env` if needed:

| Variable | Default | Meaning |
|---|---|---|
| `DECISION_API_KEY` | *(required)* | Gateway key |
| `DECISION_URL` | *(required)* | Service endpoint, e.g. `http://your-gateway-host/v1/systemone` |
| `DECISION_MODEL` | `decision` | Gateway's model name |

## How it works

- The text to analyze goes in `state`.
- `questions` is a dict keyed by a name you choose; the answer comes back under the same name.
- A `choice` question lists its options in `criteria` as `"option": "when to pick it"`.
- The reply contains `choice` (the pick), `confidence` (0-1), and `probabilities`
  (a score for every option; they sum to ~1).

## Route note

The service exposes two entry points:

- `/v1/systemone` — **this client.** Every question type, works with plain HTTP.
- `/v1/decisions` — OpenAI SDK compatibility (`client.decisions.create()`),
  limited to `predicate`, `choice`, and `score`.
