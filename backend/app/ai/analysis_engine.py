from app.semantic.metrics import get_metric_definition
from sqlalchemy.orm import Session

from app.services.analytics_service import (
    get_total_sales,
    get_total_profit,
    get_sales_by_region,
    get_sales_by_category,
)


def analyze_business_performance(db: Session):
    # -----------------------------------
# Retrieve governed metric definitions
# -----------------------------------
    sales_metric = get_metric_definition("total_sales")
    profit_metric = get_metric_definition("total_profit")
    
    
    """
    Performs a governed multi-step business analysis.

    The analysis uses only approved analytics-service functions.
    It does not generate or execute AI-created SQL.
    """
    
    

    # -----------------------------------
    # Step 1: Retrieve overall KPIs
    # -----------------------------------

    total_sales = get_total_sales(db)
    total_profit = get_total_profit(db)

    # -----------------------------------
    # Step 2: Retrieve regional breakdown
    # -----------------------------------

    region_data = get_sales_by_region(db)

    regions = [
        {
            "region": row.Region,
            "sales": round(float(row.Sales), 2),
            "profit": round(float(row.Profit), 2)
        }
        for row in region_data
    ]

    # -----------------------------------
    # Step 3: Retrieve category breakdown
    # -----------------------------------

    category_data = get_sales_by_category(db)

    categories = [
        {
            "category": row.Category,
            "sales": round(float(row.Sales), 2)
        }
        for row in category_data
    ]

    # -----------------------------------
    # Step 4: Identify strongest segments
    # -----------------------------------

    top_region = max(
        regions,
        key=lambda item: item["sales"]
    )

    top_category = max(
        categories,
        key=lambda item: item["sales"]
    )

    # -----------------------------------
    # Step 5: Return transparent analysis
    # -----------------------------------

    return {
        "analysis_type": "governed_business_drilldown",

        "steps": [
            {
    "step": 1,
    "action": "Retrieved governed metric definitions from the Semantic Layer."
},
            {
                "step": 2,
                "action": "Analyzed sales and profit by region."
            },
            {
                "step": 3,
                "action": "Analyzed sales by product category."
            },
            {
                "step": 4,
                "action": "Identified the strongest region and category."
            }
        ],

        "overall_metrics": {
            "total_sales": round(float(total_sales), 2),
            "total_profit": round(float(total_profit), 2)
        },
        "semantic_metrics": {
    "total_sales": sales_metric,
    "total_profit": profit_metric
},

        "top_region": top_region,

        "top_category": top_category,
        "regional_performance": regions,

"category_performance": categories,

        "summary": (
            f"The strongest sales region is {top_region['region']} "
            f"with sales of {top_region['sales']:,.2f}. "
            f"The strongest product category is "
            f"{top_category['category']} with sales of "
            f"{top_category['sales']:,.2f}."
        )
    }