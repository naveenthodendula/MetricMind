SEMANTIC_METRICS = {
    "total_sales": {
        "name": "Total Sales",
        "description": "The sum of all sales values in the dataset.",
        "formula": "SUM(Sales)",
        "business_definition": "Total revenue generated from all recorded sales."
    },

    "total_profit": {
        "name": "Total Profit",
        "description": "The sum of all profit values in the dataset.",
        "formula": "SUM(Profit)",
        "business_definition": "Net profit generated from all recorded sales."
    },

    "total_orders": {
        "name": "Total Orders",
        "description": "The count of unique customer orders.",
        "formula": "COUNT(DISTINCT Order_ID)",
        "business_definition": "The total number of unique orders."
    },

    "average_sales": {
        "name": "Average Sales",
        "description": "The average sales value per record.",
        "formula": "AVG(Sales)",
        "business_definition": "The average revenue generated per sales record."
    },

    "top_customer": {
        "name": "Top Customer",
        "description": "The customer with the highest total sales.",
        "formula": "MAX(SUM(Sales) GROUP BY Customer_Name)",
        "business_definition": "The customer generating the highest total sales."
    },

    "top_region": {
        "name": "Highest Sales Region",
        "description": "The region with the highest total sales.",
        "formula": "MAX(SUM(Sales) GROUP BY Region)",
        "business_definition": "The region generating the highest total sales."
    },

    "top_category": {
        "name": "Highest Sales Category",
        "description": "The category with the highest total sales.",
        "formula": "MAX(SUM(Sales) GROUP BY Category)",
        "business_definition": "The product category generating the highest total sales."
    },

    "best_month": {
        "name": "Best Sales Month",
        "description": "The month with the highest total sales.",
        "formula": "MAX(SUM(Sales) GROUP BY Month)",
        "business_definition": "The month generating the highest total sales."
    }
}


def get_metric_definition(metric_key: str):
    """
    Returns the governed definition of a business metric.
    """

    return SEMANTIC_METRICS.get(metric_key)


def get_all_metric_definitions():
    """
    Returns all governed business metric definitions.
    """

    return SEMANTIC_METRICS