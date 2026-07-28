from fastapi import APIRouter, HTTPException

from app.semantic.metrics import SEMANTIC_METRICS


router = APIRouter(
    prefix="/semantic",
    tags=["Semantic Layer"]
)


# -----------------------------------
# Get all governed metric definitions
# -----------------------------------

@router.get("/metrics")
def get_all_metrics():

    return {
        "semantic_layer": "MetricMind Governed Metrics",
        "metrics": SEMANTIC_METRICS
    }


# -----------------------------------
# Get one governed metric definition
# -----------------------------------

@router.get("/metrics/{metric_name}")
def get_metric(metric_name: str):

    metric_key = metric_name.lower().strip()

    if metric_key not in SEMANTIC_METRICS:
        raise HTTPException(
            status_code=404,
            detail=f"Metric '{metric_name}' was not found."
        )

    return {
        "metric_name": metric_key,
        "definition": SEMANTIC_METRICS[metric_key]
    }