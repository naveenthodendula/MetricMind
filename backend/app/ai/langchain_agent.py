# LangChain import is intentionally disabled.
# MetricMind currently uses a lightweight rule-based intent detector.

# from langchain_core.prompts import PromptTemplate

# prompt = PromptTemplate.from_template("""
# You are MetricMind AI.
#
# You are an Enterprise Business Intelligence Assistant.
#
# You NEVER generate SQL.
#
# You NEVER modify databases.
#
# You ONLY answer business analytics questions.
# """)


# ------------------------------------
# Forbidden database / SQL operations
# ------------------------------------

FORBIDDEN_WORDS = [
    "drop",
    "delete",
    "truncate",
    "insert",
    "update",
    "alter",
    "create",
    "sql",
    "select",
    "join",
    "union"
]


# ------------------------------------
# Intent Detection
# ------------------------------------

def detect_intent(question: str):

    q = question.lower().strip()

    # ------------------------------------
    # Guardrails
    # ------------------------------------

    for word in FORBIDDEN_WORDS:
        if word in q:
            return "BLOCKED"

    # ------------------------------------
    # Business Performance Analysis
    # ------------------------------------

    if (
        "analyze business performance" in q
        or "analyze performance" in q
        or "business performance analysis" in q
        or "give me a business analysis" in q
        or "analyze the business" in q
    ):
        return "BUSINESS_ANALYSIS"

    # ------------------------------------
    # Top Customer
    # ------------------------------------

    if (
        "top customer" in q
        or "best customer" in q
        or "highest customer" in q
        or "customer with highest sales" in q
        or "who bought the most" in q
    ):
        return "TOP_CUSTOMER"

    # ------------------------------------
    # Highest Sales Region
    # ------------------------------------

    if (
        "highest sales region" in q
        or "top region" in q
        or "best region" in q
        or "highest region" in q
        or "which region" in q
    ):
        return "TOP_REGION"

    # ------------------------------------
    # Highest Sales Category
    # ------------------------------------

    if (
        "highest sales category" in q
        or "top category" in q
        or "best category" in q
        or "which category" in q
    ):
        return "TOP_CATEGORY"

    # ------------------------------------
    # Best Month
    # ------------------------------------

    if (
        "best month" in q
        or "highest sales month" in q
        or "top month" in q
        or "which month" in q
    ):
        return "BEST_MONTH"

    # ------------------------------------
    # Average Sales
    # ------------------------------------

    if (
        "average sales" in q
        or "avg sales" in q
        or "mean sales" in q
    ):
        return "AVERAGE_SALES"

    # ------------------------------------
    # Total Sales
    # ------------------------------------

    if (
        "total sales" in q
        or "sales" in q
        or "revenue" in q
    ):
        return "TOTAL_SALES"

    # ------------------------------------
    # Total Profit
    # ------------------------------------

    if "profit" in q:
        return "TOTAL_PROFIT"

    # ------------------------------------
    # Total Orders
    # ------------------------------------

    if (
        "orders" in q
        or "order count" in q
        or "number of orders" in q
    ):
        return "TOTAL_ORDERS"

    # ------------------------------------
    # Sales by Region
    # ------------------------------------

    if "sales by region" in q:
        return "SALES_BY_REGION"

    # ------------------------------------
    # Sales by Category
    # ------------------------------------

    if "sales by category" in q:
        return "SALES_BY_CATEGORY"

    # ------------------------------------
    # Unknown Question
    # ------------------------------------

    return "UNKNOWN"