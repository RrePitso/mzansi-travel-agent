from smolagents import tool

# MADE-UP prices: total for 2 people, 2 days
TRIPS = {"Pretoria": 1400, "Johannesburg": 1650, "Hartbeespoort": 2300}

@tool
def affordable_trips(budget: int) -> str:
    """Lists trips that fit a budget, using made-up prices.

    Args:
        budget: Total budget in rand.
    """
    found = [f"{place}: R{cost} (made-up)"
             for place, cost in TRIPS.items() if cost <= budget]
    return "\n".join(found) or "No trips fit this budget."

