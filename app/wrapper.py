import time
import os
from dotenv import load_dotenv
load_dotenv()

from groq import Groq
from app.metrics import REQUEST_LATENCY, TOKENS_USED, COST_TOTAL, REQUEST_COUNT

PRICING = {
    "llama-3.3-70b-versatile": {"prompt": 0.00059, "completion": 0.00079},
    "llama-3.1-8b-instant":    {"prompt": 0.00005, "completion": 0.00008},
}

def tracked_chat(model: str, messages: list) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    print(f"[debug] GROQ_API_KEY loaded: {'YES' if api_key else 'NO - CHECK YOUR .env FILE'}")
    client = Groq(api_key=api_key)
    start_time = time.time()
    status = "success"
    cost = 0.0
    try:
        response = client.chat.completions.create(model=model, messages=messages)
        usage = response.usage
        prompt_tokens     = usage.prompt_tokens
        completion_tokens = usage.completion_tokens
        TOKENS_USED.labels("prompt").inc(prompt_tokens)
        TOKENS_USED.labels("completion").inc(completion_tokens)
        prices = PRICING.get(model, {"prompt": 0.0, "completion": 0.0})
        cost = (prompt_tokens / 1000) * prices["prompt"] + (completion_tokens / 1000) * prices["completion"]
        COST_TOTAL.inc(cost)
        return response.choices[0].message.content
    except Exception as e:
        status = "error"
        print(f"[wrapper] API error: {e}")
        raise
    finally:
        elapsed = time.time() - start_time
        REQUEST_LATENCY.observe(elapsed)
        REQUEST_COUNT.labels(model, status).inc()
        print(f"[{model}] latency={elapsed:.2f}s | cost=${cost:.6f} | status={status}")