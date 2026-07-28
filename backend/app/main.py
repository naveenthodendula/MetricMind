from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.sales import router as sales_router
from app.routes.metrics import router as metrics_router
from app.routes.analytics import router as analytics_router
from app.routes.ask import router as ask_router
from app.routes.semantic import router as semantic_router
from app.routes.health import router as health_router

app = FastAPI(
    title="MetricMind API",
    version="1.0.0"
)

# -----------------------------------
# Enable CORS
# -----------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------------
# Register Routers
# -----------------------------------

# sales.py has no prefix
app.include_router(sales_router, prefix="/sales", tags=["Sales"])

# metrics.py has no prefix
app.include_router(metrics_router, prefix="/metrics", tags=["Metrics"])

# analytics.py ALREADY has prefix="/analytics"
app.include_router(analytics_router)

# ask.py endpoint is "/ask"
app.include_router(ask_router)
app.include_router(semantic_router)

# health.py endpoint is "/health"
app.include_router(health_router)

# -----------------------------------
# Home
# -----------------------------------
@app.get("/")
def home():
    return {
        "message": "Welcome to MetricMind Backend 🚀"
    }