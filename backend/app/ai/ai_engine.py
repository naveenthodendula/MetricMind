from datetime import datetime

from app.ai.langchain_agent import detect_intent
from app.ai.analysis_engine import analyze_business_performance

from app.services.analytics_service import (
    get_total_sales,
    get_total_profit,
    get_total_orders,
    get_average_sales,
    get_top_customer,
    get_best_region,
    get_best_category,
    get_best_month,
    get_sales_by_region,
    get_sales_by_category,
)

from app.semantic.metrics import get_metric_definition


def create_response(
    intent: str,
    metric_key: str,
    value,
    explanation: str
):
    """
    Creates a governed AI response using the semantic
    definition of the requested business metric.
    """

    metric_definition = get_metric_definition(metric_key)

    return {
        "intent": intent,
        "metric": metric_definition["name"],
        "value": value,
        "explanation": explanation,
        "semantic_definition": metric_definition,
        "timestamp": datetime.now().isoformat()
    }


def process_question(question: str, db):

    intent = detect_intent(question)

    # ------------------------------------
    # Business Performance Analysis
    # ------------------------------------
    if intent == "BUSINESS_ANALYSIS":

        analysis = analyze_business_performance(db)

        return {
    "intent": "BUSINESS_ANALYSIS",

    "analysis": analysis,

    "api_call": {
        "endpoint": "POST /ask",
        "service": "MetricMind Analytics Engine",
        "query_type": "Governed Business Analysis",
        "database": "MySQL",
        "semantic_layer": "MetricMind Semantic Metrics",
        "sql_generated": False,
        "status": "Success"
    },

    "timestamp": datetime.now().isoformat()
}

    # ------------------------------------
    # Total Sales
    # ------------------------------------
    elif intent == "TOTAL_SALES":

        sales = get_total_sales(db)

        return create_response(
            intent="TOTAL_SALES",
            metric_key="total_sales",
            value=round(sales, 2),
            explanation=f"The total sales are ${sales:,.2f}."
        )

    # ------------------------------------
    # Total Profit
    # ------------------------------------
    elif intent == "TOTAL_PROFIT":

        profit = get_total_profit(db)

        return create_response(
            intent="TOTAL_PROFIT",
            metric_key="total_profit",
            value=round(profit, 2),
            explanation=f"The total profit is ${profit:,.2f}."
        )

    # ------------------------------------
    # Total Orders
    # ------------------------------------
    elif intent == "TOTAL_ORDERS":

        orders = get_total_orders(db)

        return create_response(
            intent="TOTAL_ORDERS",
            metric_key="total_orders",
            value=orders,
            explanation=f"There are {orders:,} total orders."
        )

    # ------------------------------------
    # Average Sales
    # ------------------------------------
    elif intent == "AVERAGE_SALES":

        average_sales = get_average_sales(db)

        return create_response(
            intent="AVERAGE_SALES",
            metric_key="average_sales",
            value=round(average_sales, 2),
            explanation=f"The average sales value is ${average_sales:,.2f}."
        )

    # ------------------------------------
    # Top Customer
    # ------------------------------------
    elif intent == "TOP_CUSTOMER":

        customer = get_top_customer(db)

        return create_response(
            intent="TOP_CUSTOMER",
            metric_key="top_customer",
            value={
                "customer": customer.Customer_Name,
                "sales": round(customer.Sales, 2)
            },
            explanation=(
                f"{customer.Customer_Name} is the top customer "
                f"with total sales of ${customer.Sales:,.2f}."
            )
        )

    # ------------------------------------
    # Highest Sales Region
    # ------------------------------------
    elif intent == "TOP_REGION":

        region = get_best_region(db)

        return create_response(
            intent="TOP_REGION",
            metric_key="top_region",
            value={
                "region": region.Region,
                "sales": round(region.Sales, 2)
            },
            explanation=(
                f"{region.Region} is the highest-sales region "
                f"with total sales of ${region.Sales:,.2f}."
            )
        )

    # ------------------------------------
    # Highest Sales Category
    # ------------------------------------
    elif intent == "TOP_CATEGORY":

        category = get_best_category(db)

        return create_response(
            intent="TOP_CATEGORY",
            metric_key="top_category",
            value={
                "category": category.Category,
                "sales": round(category.Sales, 2)
            },
            explanation=(
                f"{category.Category} is the highest-sales category "
                f"with total sales of ${category.Sales:,.2f}."
            )
        )

    # ------------------------------------
    # Best Sales Month
    # ------------------------------------
    elif intent == "BEST_MONTH":

        month = get_best_month(db)

        months = [
            "January", "February", "March", "April",
            "May", "June", "July", "August",
            "September", "October", "November", "December"
        ]

        month_name = months[month.Month - 1]

        return create_response(
            intent="BEST_MONTH",
            metric_key="best_month",
            value={
                "month": month_name,
                "sales": round(month.Sales, 2)
            },
            explanation=(
                f"{month_name} is the best sales month "
                f"with total sales of ${month.Sales:,.2f}."
            )
        )

    # ------------------------------------
    # Sales by Region
    # ------------------------------------
    elif intent == "SALES_BY_REGION":

        return {
            "intent": intent,
            "data": get_sales_by_region(db),
            "timestamp": datetime.now().isoformat()
        }

    # ------------------------------------
    # Sales by Category
    # ------------------------------------
    elif intent == "SALES_BY_CATEGORY":

        return {
            "intent": intent,
            "data": get_sales_by_category(db),
            "timestamp": datetime.now().isoformat()
        }

    # ------------------------------------
    # Blocked Requests
    # ------------------------------------
    elif intent == "BLOCKED":

        return {
            "status": "Blocked",
            "message": (
                "Only business analytics questions are allowed. "
                "SQL or database modification requests are prohibited."
            ),
            "timestamp": datetime.now().isoformat()
        }

    # ------------------------------------
    # Unknown Questions
    # ------------------------------------
    else:

        return {
            "intent": "UNKNOWN",
            "message": (
                "Sorry, I can only answer supported "
                "business analytics questions."
            ),
            "timestamp": datetime.now().isoformat()
        }