"""
metrics.py — Define all Prometheus metrics for the LLM Cost Monitor.
"""

from prometheus_client import Counter, Histogram, start_http_server

# ── Latency ──────────────────────────────────────────────────────────────────
REQUEST_LATENCY = Histogram(
    "llm_request_latency_seconds",
    "Time taken for each LLM API call (seconds)",
    buckets=[0.5, 1.0, 2.0, 3.0, 5.0, 10.0, 20.0, 30.0],
)

# ── Token Usage ───────────────────────────────────────────────────────────────
TOKENS_USED = Counter(
    "llm_tokens_total",
    "Total number of tokens consumed",
    ["type"],  # label values: 'prompt' or 'completion'
)

# ── Cost ──────────────────────────────────────────────────────────────────────
COST_TOTAL = Counter(
    "llm_cost_usd_total",
    "Cumulative USD cost of all LLM API calls",
)

# ── Request Count ─────────────────────────────────────────────────────────────
REQUEST_COUNT = Counter(
    "llm_requests_total",
    "Total number of LLM API requests made",
    ["model", "status"],  # e.g. model=gpt-3.5-turbo, status=success|error
)


def start_metrics_server(port: int = 8000) -> None:
    """Expose metrics at http://localhost:<port> for Prometheus to scrape."""
    start_http_server(port)
    print(f"[metrics] Prometheus endpoint running → http://localhost:{port}")
