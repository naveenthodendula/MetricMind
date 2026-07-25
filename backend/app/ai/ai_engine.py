from datetime import datetime

from app.ai.langchain_agent import detect_intent

from app.services.analytics_service import (
    get_total_sales,
    get_total_profit,
    get_total_orders,
    get_average_sales,
    get_sales_by_region,
    get_sales_by_category,
    get_monthly_sales,
    get_top_customers,
)


def process_question(question: str, db):

    intent = detect_intent(question)

    # -----------------------------------------
    # Total Sales
    # -----------------------------------------
    if intent == "TOTAL_SALES":

        sales = get_total_sales(db)

        return {
            "intent": intent,
            "metric": "Total Sales",
            "value": round(sales, 2),
            "explanation": f"The total sales are ${sales:,.2f}.",
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Total Profit
    # -----------------------------------------
    elif intent == "TOTAL_PROFIT":

        profit = get_total_profit(db)

        return {
            "intent": intent,
            "metric": "Total Profit",
            "value": round(profit, 2),
            "explanation": f"The total profit is ${profit:,.2f}.",
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Total Orders
    # -----------------------------------------
    elif intent == "TOTAL_ORDERS":

        orders = get_total_orders(db)

        return {
            "intent": intent,
            "metric": "Total Orders",
            "value": orders,
            "explanation": f"There are {orders} total orders.",
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Average Sales
    # -----------------------------------------
    elif intent == "AVERAGE_SALES":

        avg = get_average_sales(db)

        return {
            "intent": intent,
            "metric": "Average Sales",
            "value": round(avg, 2),
            "explanation": f"The average sales amount is ${avg:,.2f}.",
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Top Customer
    # -----------------------------------------
    elif intent == "TOP_CUSTOMER":

        customer = get_top_customers(db)[0]

        return {
            "intent": intent,
            "metric": "Top Customer",
            "value": customer.Customer,
            "explanation": f"{customer.Customer} is the top customer with total sales of ${customer.Sales:,.2f}.",
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Highest Sales Region
    # -----------------------------------------
    elif intent == "TOP_REGION":

        regions = get_sales_by_region(db)

        top = max(regions, key=lambda x: x.Sales)

        return {
            "intent": intent,
            "metric": "Highest Sales Region",
            "value": top.Region,
            "explanation": f"{top.Region} generated the highest sales (${top.Sales:,.2f}).",
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Highest Sales Category
    # -----------------------------------------
    elif intent == "TOP_CATEGORY":

        categories = get_sales_by_category(db)

        top = max(categories, key=lambda x: x.Sales)

        return {
            "intent": intent,
            "metric": "Highest Sales Category",
            "value": top.Category,
            "explanation": f"{top.Category} is the best performing category with sales of ${top.Sales:,.2f}.",
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Best Sales Month
    # -----------------------------------------
    elif intent == "BEST_MONTH":

        months = get_monthly_sales(db)

        top = max(months, key=lambda x: x["Sales"])

        return {
            "intent": intent,
            "metric": "Best Sales Month",
            "value": top["Month"],
            "explanation": f"{top['Month']} recorded the highest sales (${top['Sales']:,.2f}).",
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Sales by Region
    # -----------------------------------------
    elif intent == "SALES_BY_REGION":

        return {
            "intent": intent,
            "data": get_sales_by_region(db),
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Sales by Category
    # -----------------------------------------
    elif intent == "SALES_BY_CATEGORY":

        return {
            "intent": intent,
            "data": get_sales_by_category(db),
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Blocked Queries
    # -----------------------------------------
    elif intent == "BLOCKED":

        return {
            "status": "Blocked",
            "message": "Only business analytics questions are allowed. SQL or database modification requests are prohibited.",
            "timestamp": datetime.now().isoformat()
        }

    # -----------------------------------------
    # Unknown
    # -----------------------------------------
    else:

        return {
            "intent": "UNKNOWN",
            "message": "Sorry, I can only answer business analytics questions.",
            "timestamp": datetime.now().isoformat()
        }