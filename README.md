# LLM API Cost Monitor 📊

A real-time observability system that tracks **latency**, **token usage**, and **USD cost** for OpenAI API calls — with a live Grafana dashboard and budget alerts.

## Tech Stack
- **Python** — instrumentation
- **OpenTelemetry / Prometheus Client** — metrics export
- **Prometheus** — metrics storage
- **Grafana** — dashboards & alerts
- **Docker Desktop** — runs Prometheus + Grafana on Windows

## Project Structure
```
llm-cost-monitor/
├── app/
│   ├── metrics.py      # Prometheus metric definitions
│   ├── wrapper.py      # Tracked LLM API call function
│   └── main.py         # Entry point — sends prompts in a loop
├── infra/
│   ├── docker-compose.yml
│   └── prometheus.yml
├── .env.example
├── requirements.txt
└── README.md
```

## Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/YOUR_USERNAME/llm-cost-monitor.git
cd llm-cost-monitor
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

### 2. Add your API Key
```bash
copy .env.example .env
# Edit .env and paste your OpenAI API key
```

### 3. Start Prometheus + Grafana
```bash
cd infra
docker compose up -d
cd ..
```

### 4. Run the App
```bash
python -m app.main
```

### 5. View Metrics
| Service | URL |
|---|---|
| Raw metrics | http://localhost:8000 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

Grafana login: **admin / admin123**

## Grafana Dashboard — PromQL Queries

| Panel | Query |
|---|---|
| Latency p95 | `histogram_quantile(0.95, rate(llm_request_latency_seconds_bucket[5m]))` |
| Total Cost (USD) | `llm_cost_usd_total` |
| Tokens / min | `rate(llm_tokens_total[1m]) * 60` |
| Requests / min | `rate(llm_requests_total[1m]) * 60` |

## What I Learned
- How to instrument Python code with Prometheus metrics
- Difference between counters, histograms, and gauges
- How Prometheus scrapes and stores time-series data
- Building Grafana dashboards with PromQL queries
- Running multi-container apps with Docker Compose

Author: Bhavana Sunkari