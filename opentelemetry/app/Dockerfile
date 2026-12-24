FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir fastapi==0.115.8 uvicorn==0.34.0 prometheus-client==0.21.1 \
  opentelemetry-sdk==1.30.0 opentelemetry-exporter-otlp-proto-http==1.30.0 \
  opentelemetry-instrumentation-fastapi==0.51b0
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
