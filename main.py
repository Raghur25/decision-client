"""Client for the hosted decision service (POST /v1/systemone).

Reads the gateway key from .env, sends one classification request, prints the answer.
Run with:  uv run main.py
"""
import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

API_KEY = os.environ["DECISION_API_KEY"].strip()
URL = os.environ["DECISION_URL"].strip()
MODEL = os.environ.get("DECISION_MODEL", "decision").strip()

REQUEST = {
    "model": MODEL,
    "state": "I want to change the delivery address for order #12345.",
    "questions": {
        "team": {
            "type": "choice",
            "instructions": "Which department should handle the message?",
            "criteria": {
                "sales": "new products and prices",
                "logistics": "orders and deliveries",
                "technical": "technical problems",
            },
        },
    },
}

response = requests.post(
    URL,
    headers={"Authorization": "Bearer " + API_KEY},
    json=REQUEST,
    timeout=120,
)
data = response.json()

print("HTTP", response.status_code)
print(json.dumps(data, indent=2, ensure_ascii=False))

team = data.get("answers", {}).get("team", {})
if team:
    print("department =", team.get("choice"))
    print("confidence =", team.get("confidence"))