import logging, random, time
from fastapi import FastAPI, HTTPException, Request, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry._logs import set_logger_provider
from opentelemetry.sdk._logs import LoggerProvider, LoggingHandler
from opentelemetry.sdk._logs.export import BatchLogRecordProcessor
from opentelemetry.exporter.otlp.proto.http._log_exporter import OTLPLogExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

resource = Resource.create({"service.name": "shop"})

# Traces go to Jaeger
tp = TracerProvider(resource=resource)
tp.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint="http://jaeger:4318/v1/traces")))
trace.set_tracer_provider(tp)
tracer = trace.get_tracer("shop")

# Logs go to Loki
lp = LoggerProvider(resource=resource)
lp.add_log_record_processor(BatchLogRecordProcessor(OTLPLogExporter(endpoint="http://loki:3100/otlp/v1/logs")))
set_logger_provider(lp)
log = logging.getLogger("shop")
log.setLevel(logging.INFO)
log.addHandler(LoggingHandler(logger_provider=lp))
log.addHandler(logging.StreamHandler())

# Metrics are scraped by Prometheus
REQUESTS = Counter("shop_requests_total", "HTTP requests", ["path", "status"])
LATENCY = Histogram("shop_request_seconds", "Request duration", ["path"])
ORDERS = Counter("shop_orders_total", "Successful orders")

app = FastAPI()

@app.middleware("http")
async def measure(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    path = request.url.path
    if path != "/metrics":
        REQUESTS.labels(path, response.status_code).inc()
        LATENCY.labels(path).observe(time.time() - start)
    return response

@app.get("/")
def home():
    log.info("home page opened")
    return {"message": "shop is running", "try": "/order"}

@app.get("/order")
def order():
    with tracer.start_as_current_span("check-stock"):
        time.sleep(random.uniform(0.02, 0.1))
    with tracer.start_as_current_span("charge-payment"):
        time.sleep(random.uniform(0.05, 0.3))
        if random.random() < 0.1:
            log.error("payment failed")
            raise HTTPException(500, "payment failed")
    ORDERS.inc()
    log.info("order created")
    return {"status": "ok"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

FastAPIInstrumentor.instrument_app(app, excluded_urls="metrics")
