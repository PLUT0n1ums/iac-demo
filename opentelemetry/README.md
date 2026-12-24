# OpenTelemetry Observability Stack

## Overview
This project demonstrates application observability using OpenTelemetry, Prometheus, Grafana, Loki and Jaeger.

A FastAPI shop application generates HTTP requests, metrics, logs and distributed traces. A load generator continuously creates traffic.

## Architecture
- FastAPI: sample shop application.
- OpenTelemetry: collects and exports logs and traces.
- Prometheus: collects application metrics.
- Grafana: visualizes observability data.
- Loki: stores application logs.
- Jaeger: visualizes distributed traces.
- Load generator: continuously sends requests.

## Monitoring dashboard
1. Requests per second.
2. HTTP errors per second.
3. 95th-percentile request latency.
4. Total successful orders.
5. Application logs from Loki.

## Services and ports
| Service | Port | Purpose |
|---|---:|---|
| FastAPI | 8000 | Application |
| Prometheus | 9090 | Metrics |
| Grafana | 3000 | Dashboards |
| Loki | 3100 | Logs |
| Jaeger | 16686 | Traces |

## Requirements
- Docker
- Docker Compose

## Run the project
```bash
docker compose up -d --build
```

Check services:
```bash
docker compose ps
```

## Access the interfaces
- Application: http://localhost:8000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- Jaeger: http://localhost:16686

## Stop the project
```bash
docker compose down
```

## Learning outcomes
- Understanding metrics, logs and distributed traces.
- Instrumenting a FastAPI application with OpenTelemetry.
- Configuring Prometheus metric collection.
- Creating Grafana dashboards.
- Centralizing logs with Loki.
- Investigating distributed traces using Jaeger.