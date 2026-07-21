from app.services.analytics_service import (
    get_total_sales,
    get_total_profit,
    get_total_orders,
    get_sales_by_region,
    get_sales_by_category,
)

from app.ai.langchain_agent import detect_intent
from datetime import datetime


def process_question(question: str, db):

    intent = detect_intent(question)

    if intent == "TOTAL_SALES":

        sales = get_total_sales(db)

        return {
            "intent": intent,
            "metric": "Total Sales",
            "value": round(sales, 2),
            "explanation": f"The total sales are ${sales:,.2f}.",
            "timestamp": datetime.now().isoformat()
        }

    elif intent == "TOTAL_PROFIT":

        profit = get_total_profit(db)

        return {
            "intent": intent,
            "metric": "Total Profit",
            "value": round(profit, 2),
            "explanation": f"The total profit is ${profit:,.2f}.",
            "timestamp": datetime.now().isoformat()
        }

    elif intent == "TOTAL_ORDERS":

        orders = get_total_orders(db)

        return {
            "intent": intent,
            "metric": "Total Orders",
            "value": orders,
            "explanation": f"There are {orders} total orders.",
            "timestamp": datetime.now().isoformat()
        }

    elif intent == "SALES_BY_REGION":

        return {
            "intent": intent,
            "data": get_sales_by_region(db),
            "timestamp": datetime.now().isoformat()
        }

    elif intent == "SALES_BY_CATEGORY":

        return {
            "intent": intent,
            "data": get_sales_by_category(db),
            "timestamp": datetime.now().isoformat()
        }

    elif intent == "BLOCKED":

        return {
            "status": "Blocked",
            "message": "Only business analytics questions are allowed. SQL or database modification requests are prohibited.",
            "timestamp": datetime.now().isoformat()
        }

    else:

        return {
            "intent": "UNKNOWN",
            "message": "Sorry, I can only answer business analytics questions.",
            "timestamp": datetime.now().isoformat()
        }