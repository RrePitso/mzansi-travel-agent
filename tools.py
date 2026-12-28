from smolagents import tool

# MADE-UP prices: per person, for 2 days
TRIPS = {"Pretoria": 700, "Johannesburg": 825, "Hartbeespoort": 1150}

@tool
def affordable_trips(budget: int, people: int) -> str:
    """Lists trips that fit a group's budget, using made-up prices.

    Args:
        budget: Total budget in rand for the whole group.
        people: Number of people travelling.
    """
    found = [f"{place}: R{cost * people} for {people} (made-up)"
             for place, cost in TRIPS.items() if cost * people <= budget]
    return "\n".join(found) or "No trips fit this budget."

@tool
def randfontein_joburg_fare(people: int) -> str:
    """Gets the return taxi fare between Randfontein and Johannesburg.

    Args:
        people: Number of people travelling.
    """
    return f"R{35 * people} return for {people} (user-reported, Nov 2026)"