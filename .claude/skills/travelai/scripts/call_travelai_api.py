import argparse
import json
import requests
import os
from validate_input import validate_travel_input

API_URL = os.getenv(
    "TRAVELAI_API_URL",
    "https://travelai-api-cjjx.onrender.com/plan"
)


def call_travelai_api(data):
    response = requests.post(
        API_URL,
        json=data,
        headers={"Content-Type": "application/json"},
        timeout=180
    )

    if response.status_code == 422:
        raise ValueError(f"Invalid input: {response.text}")

    if response.status_code == 503:
        raise RuntimeError("AI service quota exceeded. Try again later.")

    response.raise_for_status()

    result = response.json()

    if "travel_plan" not in result:
        raise RuntimeError("Invalid response from TravelAI backend.")

    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Execute TravelAI travel planning API"
    )

    parser.add_argument("--destination", required=True)
    parser.add_argument("--days", required=True, type=int)
    parser.add_argument("--budget", required=True, type=int)
    parser.add_argument("--travel-style", required=True)
    parser.add_argument("--interests", required=True)

    args = parser.parse_args()

    travel_input = {
        "destination": args.destination,
        "days": args.days,
        "budget": args.budget,
        "travel_style": args.travel_style,
        "interests": args.interests
    }

    try:
        validation = validate_travel_input(travel_input)

        if not validation["valid"]:
            raise ValueError(
                "Input validation failed: "
                + "; ".join(validation["errors"])
            )

        result = call_travelai_api(travel_input)
        print(json.dumps(result, indent=2, ensure_ascii=False))

    except requests.RequestException as error:
        print(f"API request failed: {error}")
        raise SystemExit(1)

    except (ValueError, RuntimeError) as error:
        print(f"TravelAI error: {error}")
        raise SystemExit(1)