"""Mock order search that returns a large result set for eviction examples."""

import json

from langchain_core.tools import tool


_ORDER_COUNT = 1_000
_TARGET_ORDER_ID = "ORD-0500"


@tool
def search_orders(query: str) -> str:
    """Search mock orders and return a deliberately large JSON result.

    This fixture ignores the query and returns the same 1,000 mock orders so
    the agent has to locate the requested record in an evicted tool result.
    """
    orders = []
    for order_number in range(1, _ORDER_COUNT + 1):
        order_id = f"ORD-{order_number:04d}"
        orders.append(
            {
                "order_id": order_id,
                "status": "delayed" if order_id == _TARGET_ORDER_ID else "shipped",
                "region": ["north", "south", "east", "west"][order_number % 4],
                "details": (
                    f"Mock order {order_id}; packed for routine delivery; "
                    "carrier scan and customer notification recorded."
                ),
            }
        )

    return json.dumps({"query": query, "orders": orders}, indent=2)
