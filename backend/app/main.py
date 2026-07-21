from fastapi import FastAPI
from app.routes.sales import router as sales_router
from app.routes.metrics import router as metrics_router
from app.routes.analytics import router as analytics_router
from app.routes.ask import router as ask_router
from app.routes.health import router as health_router
app = FastAPI(
    title="MetricMind API",
    version="1.0.0"
)

app.include_router(sales_router)
app.include_router(metrics_router)
app.include_router(analytics_router)
app.include_router(ask_router)
app.include_router(health_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to MetricMind Backend 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "Running"
    }