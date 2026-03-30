"""
main.py — Entry point for the LLM Cost Monitor.

Starts the Prometheus metrics server, then repeatedly sends
sample prompts to the OpenAI API so you can watch the
Grafana dashboard fill up with real data.
"""

import time
import os
from dotenv import load_dotenv
from app.metrics import start_metrics_server
from app.wrapper import tracked_chat

# Load OPENAI_API_KEY from .env file
load_dotenv()

# ── Sample Prompts ────────────────────────────────────────────────────────────
# These cycle continuously so your dashboard gets live data.
PROMPTS = [
    "Explain what observability means in software in 2 sentences.",
    "What is a Prometheus counter? Answer in 1 sentence.",
    "Give me 3 tips for reducing OpenAI API costs.",
    "What is the difference between a metric and a trace?",
    "Explain Grafana dashboards in simple terms.",
]

MODEL = "llama-3.3-70b-versatile"
DELAY = 10                 # Seconds between each API call


if __name__ == "__main__":
    # Start Prometheus metrics endpoint at http://localhost:8000
    start_metrics_server(port=8000)

    print(f"\n{'='*55}")
    print(f"  LLM Cost Monitor — Running")
    print(f"  Model   : {MODEL}")
    print(f"  Metrics : http://localhost:8000")
    print(f"  Delay   : {DELAY}s between calls")
    print(f"{'='*55}\n")

    prompt_index = 0

    while True:
        prompt = PROMPTS[prompt_index % len(PROMPTS)]
        prompt_index += 1

        print(f"\n[prompt] {prompt}")

        try:
            reply = tracked_chat(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
            )
            # Print first 80 chars of reply so you can see it's working
            print(f"[reply]  {reply[:80]}{'...' if len(reply) > 80 else ''}")

        except Exception as e:
            print(f"[error]  {e}")

        print(f"[wait]   Sleeping {DELAY}s...")
        time.sleep(DELAY)
