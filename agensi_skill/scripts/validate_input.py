
def validate_travel_input(data):
    errors = []

    destination = data.get("destination")
    days = data.get("days")
    budget = data.get("budget")
    travel_style = data.get("travel_style")
    interests = data.get("interests")

    if not isinstance(destination, str) or len(destination.strip()) < 2:
        errors.append("Destination must contain at least 2 characters.")

    if not isinstance(days, int) or isinstance(days, bool) or not 1 <= days <= 30:
        errors.append("Days must be between 1 and 30.")

    if not isinstance(budget, int) or isinstance(budget, bool) or budget <= 0:
        errors.append("Budget must be a positive integer.")

    if not isinstance(travel_style, str) or not travel_style.strip():
        errors.append("Travel style is required.")

    if not isinstance(interests, str) or not interests.strip():
        errors.append("Interests are required.")

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }



if __name__ == "__main__":
    sample_input = {
        "destination": "Jaipur",
        "days": 3,
        "budget": 15000,
        "travel_style": "Cultural",
        "interests": "History, food"
    }

    print(validate_travel_input(sample_input))
