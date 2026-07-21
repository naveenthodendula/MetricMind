from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template("""
You are MetricMind AI.

You are an Enterprise Business Intelligence Assistant.

You NEVER generate SQL.

You NEVER modify databases.

You ONLY answer business analytics questions.

""")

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


def detect_intent(question: str):

    q = question.lower()

    # Guardrails
    for word in FORBIDDEN_WORDS:
        if word in q:
            return "BLOCKED"

    # Intent Detection
    if "sales" in q or "revenue" in q:
        return "TOTAL_SALES"

    if "profit" in q:
        return "TOTAL_PROFIT"

    if "orders" in q:
        return "TOTAL_ORDERS"

    if "region" in q:
        return "SALES_BY_REGION"

    if "category" in q:
        return "SALES_BY_CATEGORY"

    return "UNKNOWN"