import os
from dotenv import load_dotenv
from typing import TypedDict
from langgraph.graph import StateGraph
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai.chat_models import GoogleRateLimitError
import requests
import streamlit as st
import time
import re
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is missing!")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    temperature=0,
    google_api_key=GOOGLE_API_KEY
)


class TravelState(TypedDict):
    destination: str
    days: int
    budget: int
    travel_style: str
    interests: str
    weather: str
    destination_plan: str
    itinerary_plan: str
    budget_plan: str
    final_plan: str
def get_weather(city):


        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        try:
            geo_response = requests.get(
                geo_url,
                params={
                    "name": city,
                    "count": 1
                },
                timeout=10
            )

            geo_response.raise_for_status()

            geo_data = geo_response.json()

            if not geo_data.get("results"):
                return "Weather information not found."

            location = geo_data["results"][0]

            latitude = location["latitude"]
            longitude = location["longitude"]

            weather_url = "https://api.open-meteo.com/v1/forecast"

            weather_response = requests.get(
                weather_url,
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": "temperature_2m,relative_humidity_2m"
                },
                timeout=10
            )

            weather_response.raise_for_status()

            weather_data = weather_response.json()

            if "current" not in weather_data:
                return "Current weather information unavailable."

            current = weather_data["current"]

            return (
                f"Temperature: {current['temperature_2m']}°C, "
                f"Humidity: {current['relative_humidity_2m']}%"
            )

        except requests.exceptions.Timeout:
            return "Weather API request timed out."

        except requests.exceptions.RequestException as error:
            return f"Weather API error: {error}"

        except (KeyError, ValueError, TypeError):
            return "Invalid weather API response."


def get_location_info(city):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    try:
        response = requests.get(
            url,
            params={
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            },
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if not data.get("results"):
            return {"error": "Location not found"}

        location = data["results"][0]

        return {
            "city": location.get("name"),
            "country": location.get("country"),
            "latitude": location.get("latitude"),
            "longitude": location.get("longitude"),
            "timezone": location.get("timezone")
        }

    except requests.exceptions.Timeout:
        return {"error": "Location API request timed out"}

    except requests.exceptions.RequestException as error:
        return {"error": f"Location API error: {error}"}

    except (ValueError, KeyError, TypeError):
        return {"error": "Invalid location API response"}


def weather_agent(state: TravelState):
    location = get_location_info(state["destination"])
    weather = get_weather(state["destination"])
    return {"location_info": location,
            ""
            "weather": weather}


def destination_agent(state: TravelState):


    prompt = f"""
    Suggest tourist places and attractions in
    {state['destination']}.

    Travel duration: {state['days']} days.
    Travel style: {state['travel_style']}
    Interests: {state['interests']}

    Recommend places matching these preferences.

    IMPORTANT RULES:
    1. Recommend attractions suitable for the given travel duration.
    2. Do not generate a day-wise itinerary.
    3. Do not suggest 2-day, 3-day, or any other sample itinerary.
    4. Only provide destination information, attractions,
       cultural highlights, and relevant travel suggestions.
    5. The itinerary will be generated separately by the Itinerary Agent.
    """


    for attempt in range(3):

        try:
            response = llm.invoke(prompt)

            content = response.content

            if isinstance(content, list):
                content = "".join(
                    item.get("text", "")
                    if isinstance(item, dict)
                    else str(item)
                    for item in content
                )

            return {"destination_plan": content}

        except GoogleRateLimitError as error:
            raise RuntimeError(
                "Gemini API daily quota exceeded. "
                "Wait for quota reset or check API billing."
            ) from error

        except Exception as error:

            if attempt == 2:
                raise RuntimeError(
                    f"Destination Agent failed after 3 attempts: {error}"
                ) from error

            print(f"Request failed. Retrying {attempt + 2}/3...")
            time.sleep(2 ** attempt)

def itinerary_agent(state: TravelState):

    prompt = f"""
    Create a {state['days']}-day travel itinerary
    for {state['destination']}.

    Travel style: {state['travel_style']}
    Interests: {state['interests']}
    Total user budget: ₹{state['budget']}

    REQUIREMENTS:

    1. Create exactly {state['days']} days.
    2. Label each day clearly.
    3. Include morning, afternoon and evening activities.
    4. Personalize activities to travel style and interests.
    5. Arrange attractions in logical geographical order.
    6. Avoid unnecessary backtracking between locations.
    7. Keep the schedule realistic and balanced.
    8. Allow sufficient travel time between attractions.
    9. Include reasonable breaks for meals and rest.
    10. Avoid scheduling distant attractions back-to-back.
    11. Do not assume that travel between locations takes
        only 10-15 minutes.
    12. Include buffer time for traffic, parking and queues.
    13. Do not schedule activities beyond their likely
        visiting hours. If uncertain, mention verification.

    BUDGET-AWARE RECOMMENDATIONS:

    - Consider the user's total budget of ₹{state['budget']}.
    - Prefer affordable and practical activities.
    - Recommend restaurants appropriate for the budget.
    - Avoid premium restaurants if they conflict with
      the user's available budget.
    - Prefer local food experiences and reasonably
      priced dining options.
    - Do not invent exact restaurant prices or ticket prices.
    - Do not calculate individual expenses or total costs.
    - The Budget Agent handles all financial calculations.

    ROUTE OPTIMIZATION:

    - Group nearby attractions together.
    - Avoid unnecessary route backtracking.
    - Consider attraction locations before deciding
      the visit sequence.
    - Place attractions along the route where practical.
    - Do not create unrealistic sunset or travel connections.
    - Keep sufficient transition time between activities.

    DURATION VALIDATION:

    - Generate exactly {state['days']} days.
    - Never add extra days.
    - Never include alternative day-wise itineraries.
    - The itinerary must end at Day {state['days']}.

    OUTPUT RESTRICTIONS:

    - Do not generate a separate budget breakdown.
    - Do not provide accommodation cost estimates.
    - Do not provide food or transportation cost estimates.
    - Do not calculate ticket or activity expenses.
    - Focus only on activities, locations, timings,
      route order and practical travel guidance.

    Return a clear and practical day-wise itinerary.
    """

    response = llm.invoke(prompt)

    content = response.content

    if isinstance(content, list):
        content = "".join(
            item.get("text", "")
            if isinstance(item, dict)
            else str(item)
            for item in content
        )

    return {"itinerary_plan": content}

def budget_agent(state: TravelState):

    budget = state["budget"]
    days = state["days"]

    if budget <= 0 or days <= 0:
        return {
            "budget_plan": "Invalid budget or trip duration."
        }

    accommodation = round(budget * 0.40, 2)
    food = round(budget * 0.20, 2)
    transportation = round(budget * 0.20, 2)
    activities = round(budget * 0.20, 2)

    total_estimated = (
        accommodation
        + food
        + transportation
        + activities
    )

    remaining = budget - total_estimated

    daily_budget = round(budget / days, 2)

    return {
        "budget_plan": (
            f"SMART BUDGET PLAN\n"
            f"Total Budget: ₹{budget}\n"
            f"Trip Duration: {days} days\n"
            f"Daily Budget: ₹{daily_budget}\n"
            f"Accommodation: ₹{accommodation}\n"
            f"Food: ₹{food}\n"
            f"Transportation: ₹{transportation}\n"
            f"Activities: ₹{activities}\n"
            f"Estimated Trip Cost: ₹{total_estimated}\n"
            f"Remaining Budget: ₹{remaining}"
        )
    }

def review_agent(state: TravelState):

        destination = state.get("destination", "")
        days = state.get("days", 0)
        budget = state.get("budget", 0)

        destination_plan = state.get("destination_plan", "")
        itinerary = state.get("itinerary_plan", "")
        budget_plan = state.get("budget_plan", "")
        weather = state.get("weather", "")

        validation_messages = []

        # 1. Basic input validation

        if not destination:
            validation_messages.append("Destination is missing.")

        if not isinstance(days, int) or isinstance(days, bool) or days <= 0:
            validation_messages.append("Invalid trip duration.")

        if not isinstance(budget, (int, float)) or isinstance(budget, bool) or budget <= 0:
            validation_messages.append("Invalid travel budget.")

        # 2. Required information validation

        if not destination_plan:
            validation_messages.append("Destination recommendations missing.")

        if not itinerary:
            validation_messages.append("Itinerary information missing.")

        if not weather:
            validation_messages.append("Weather information unavailable.")

        if not budget_plan:
            validation_messages.append("Budget information missing.")

        # 3. Itinerary day validation

        if itinerary and isinstance(days, int) and days > 0:

            day_numbers = re.findall(
                r"\bDay\s+(\d+)\b",
                itinerary,
                re.IGNORECASE
            )

            actual_days = sorted(set(int(day) for day in day_numbers))
            expected_days = list(range(1, days + 1))

            if actual_days != expected_days:
                validation_messages.append(
                    f"Itinerary days mismatch. Expected {expected_days}, "
                    f"but found {actual_days}."
                )
        # 4. Destination recommendation validation

        print("DEBUG destination_plan:", repr(destination_plan))
        print("DEBUG destination_plan type:", type(destination_plan))
        print("DEBUG requested days:", repr(days))

        if (
                destination_plan
                and isinstance(days, int)
                and not isinstance(days, bool)
                and days > 0
        ):

            # Detect duration-specific itinerary headings
            destination_days = re.findall(
                r"(?im)^\s*"
                r"(?:#{1,6}\s*)?"
                r"(?:\*\*)?"
                r"(?:Suggested|Recommended|Sample|Proposed)"
                r"\s+(\d+)\s*[- ]Day\b",
                destination_plan
            )

            print("DEBUG destination_days:", destination_days)

            # Find duration mismatches
            extra_duration = [
                int(day)
                for day in destination_days
                if int(day) != days
            ]

            if extra_duration:
                validation_messages.append(
                    "Destination recommendations contain an itinerary "
                    f"for a different duration: {extra_duration}. "
                    f"Requested duration is {days} days."
                )
        # 5. Budget validation

        if budget_plan and isinstance(budget, (int, float)):

            estimated_match = re.search(
                r"Estimated Trip Cost:\s*₹?\s*([\d,]+(?:\.\d+)?)",
                budget_plan,
                re.IGNORECASE
            )

            remaining_match = re.search(
                r"Remaining Budget:\s*₹?\s*(-?[\d,]+(?:\.\d+)?)",
                budget_plan,
                re.IGNORECASE
            )

            component_patterns = {
                "Accommodation": r"Accommodation:\s*₹?\s*([\d,]+(?:\.\d+)?)",
                "Food": r"Food:\s*₹?\s*([\d,]+(?:\.\d+)?)",
                "Transportation": r"Transportation:\s*₹?\s*([\d,]+(?:\.\d+)?)",
                "Activities": r"Activities:\s*₹?\s*([\d,]+(?:\.\d+)?)"
            }

            if not estimated_match:
                validation_messages.append(
                    "Estimated trip cost missing from budget plan."
                )

            if not remaining_match:
                validation_messages.append(
                    "Remaining budget missing from budget plan."
                )

            if estimated_match:

                estimated_cost = float(
                    estimated_match.group(1).replace(",", "")
                )

                if estimated_cost > budget:
                    validation_messages.append(
                        "Estimated trip cost exceeds total budget."
                    )

                if remaining_match:

                    remaining_budget = float(
                        remaining_match.group(1).replace(",", "")
                    )

                    expected_remaining = budget - estimated_cost

                    if abs(remaining_budget - expected_remaining) > 0.01:
                        validation_messages.append(
                            "Remaining budget calculation is incorrect."
                        )

                component_total = 0
                missing_components = []

                for component, pattern in component_patterns.items():

                    match = re.search(
                        pattern,
                        budget_plan,
                        re.IGNORECASE
                    )

                    if match:
                        component_total += float(
                            match.group(1).replace(",", "")
                        )
                    else:
                        missing_components.append(component)

                if missing_components:
                    validation_messages.append(
                        "Missing budget components: "
                        + ", ".join(missing_components)
                    )

                if not missing_components and abs(
                        component_total - estimated_cost
                ) > 0.01:
                    validation_messages.append(
                        "Budget components total does not match "
                        "estimated trip cost."
                    )

        # 6. Python validation status

        validation_status = (
            "PASSED" if not validation_messages else "NEEDS ATTENTION"
        )

        issues = (
            "\n".join(validation_messages)
            if validation_messages
            else "No rule-based validation issues detected."
        )

        # 7. Gemini AI quality review

        try:

            if destination_plan and itinerary and budget_plan:

                review_prompt = f"""
                Review this travel plan for quality and consistency.

                Destination: {destination}
                Duration: {days} days
                Budget: ₹{budget}

                Destination Recommendations:
                {destination_plan}

                Itinerary:
                {itinerary}

                Budget Plan:
                {budget_plan}

                Check:
                1. Requested duration consistency.
                2. Relevance to travel interests.
                3. Logical geographical organization.
                4. Budget consistency.
                5. Realistic travel schedules.

                Identify factual uncertainty and inconsistencies.

                Do not claim that external information has been verified.

                Provide a concise quality review.
                """

                response = llm.invoke(review_prompt)

                ai_review = response.content

                if isinstance(ai_review, list):
                    ai_review = "".join(
                        item.get("text", "")
                        if isinstance(item, dict)
                        else str(item)
                        for item in ai_review
                    )

            else:
                ai_review = (
                    "AI review skipped because required information is missing."
                )

        except Exception as error:

            ai_review = f"AI quality review unavailable: {error}"

        # 8. Final report

        final_plan = f"""
    TRAVELAI - HYBRID VALIDATION REPORT

    Destination: {destination}
    Duration: {days} days
    Total Budget: ₹{budget}

    WEATHER INFORMATION:
    {weather}

    DESTINATION RECOMMENDATIONS:
    {destination_plan}

    ITINERARY:
    {itinerary}

    BUDGET BREAKDOWN:
    {budget_plan}

    PYTHON VALIDATION:
    {validation_status}

    PYTHON VALIDATION FINDINGS:
    {issues}

    GEMINI AI QUALITY REVIEW:
    {ai_review}
    """

        return {
            "final_plan": final_plan
        }

        f"""
TRAVELAI - FINAL TRAVEL PLAN

Destination: {destination}
Duration: {days} days
Total Budget: ₹{budget}

WEATHER INFORMATION:
{weather}

DESTINATION RECOMMENDATIONS:
{destination_plan}

ITINERARY:
{itinerary}

BUDGET BREAKDOWN:
{budget_plan}

VALIDATION STATUS:
{validation_status}

VALIDATION REPORT:
{issues}
"""



graph = StateGraph(TravelState)

graph.add_node("weather_agent", weather_agent)
graph.add_node("destination_agent", destination_agent)
graph.add_node("itinerary_agent", itinerary_agent)
graph.add_node("budget_agent", budget_agent)
graph.add_node("review_agent", review_agent)

print("FINAL NODES:", list(graph.nodes.keys()))

graph.set_entry_point("weather_agent")
graph.add_edge("weather_agent", "destination_agent")
graph.add_edge("destination_agent", "itinerary_agent")
graph.add_edge("itinerary_agent", "budget_agent")
graph.add_edge("budget_agent", "review_agent")

graph.set_finish_point("review_agent")

app = graph.compile()

from typing import TypedDict
from langgraph.graph import StateGraph
from langchain_google_genai import ChatGoogleGenerativeAI
import requests
import streamlit as st
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is missing!")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    temperature=0,
    google_api_key=GOOGLE_API_KEY
)
class TravelState(TypedDict):
        destination: str
        days: int
        budget: int
        travel_style: str
        interests: str
        destination_plan: str
        itinerary_plan: str   #
        budget_plan: str
        final_plan: str
        weather: str

def get_weather(city):
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search"
    geo_response = requests.get(geo_url,params={"name":city, "count":1})
    geo_data = geo_response.json()
    if "results" not in geo_data:
        return "Weather information not found."
    latitude = float  (geo_data["results"] [0]["latitude"])
    longitude =float (geo_data["results"][0]["longitude"])

    weather_url ="https://api.open-meteo.com/v1/forecast"

    print("LAT:", latitude,type(latitude))
    print("LON:", longitude,type(longitude))

    weather_response = requests.get(weather_url,params={"latitude":latitude,"longitude":longitude,"current":"temperature_2m,relative_humidity_2m"})





    print("STATUS:" ,weather_response.status_code)
    print( weather_response.text)

    weather_data = weather_response.json()
    if "current" not in weather_data:
        return f"Weather API error: {weather_data}"

    current = weather_data['current']
    return (
        f"Temperature: {current['temperature_2m']}C, "
        f"Humidity: {current['relative_humidity_2m']}%"
    )
def get_location_info(city):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
    response = requests.get(url)
    data = response.json()
    if "results" in data and data["results"]:
        location= data["results"][0]
        return {
            "city": location.get("name"),"country":
        location.get("country"),"latitude":
            location.get("latitude"),"longitude":
            location.get("longitude"),"timezone":
            location.get("timezone")

        }
    return {"error": "Location not found"
            }

def weather_agent(state: TravelState):
    location = get_location_info(state["destination"])
    weather = get_weather(state["destination"])
    return {"location_info": location,
            ""
            "weather": weather}


def destination_agent(state: TravelState):
    response = llm.invoke(f"""
    Suggest tourist places and attractions in {state['destination']}
    based on the traveler's preferences.

    Travel style: {state['travel_style']}
    Interests: {state['interests']}
    Requested trip duration: {state['days']} days.

    REQUIREMENTS:
    1. Recommend relevant tourist places and attractions.
    2. Explain their historical, cultural or recreational value.
    3. Personalize recommendations to the traveler's interests.
    4. DO NOT create any itinerary or day-wise schedule.
    5. DO NOT mention any suggested 2-day, 3-day or other duration itinerary.
    6. The separate itinerary agent will create the exact requested
       {state['days']}-day itinerary.
    7. Return only destination recommendations.

    """)
    content = response.content

    if isinstance(content, list):
        content = "".join(
            item.get("text", "") if isinstance(item, dict) else str(item)
            for item in content
        )

    return {"destination_plan": content}

def itinerary_agent(state: TravelState):

    prompt = f"""
    Create a {state['days']}-day travel itinerary
    for {state['destination']}.

    Travel style: {state['travel_style']}
    Interests: {state['interests']}
    Total available budget: ₹{state['budget']}

    REQUIREMENTS:

    1. Create exactly {state['days']} days.
    2. Clearly label Day 1, Day 2, etc.
    3. Include morning, afternoon and evening activities.
    4. Personalize activities to travel style and interests.
    5. Arrange locations in logical geographical order.
    6. Keep the schedule realistic and balanced.
    7. Include suitable timings for activities.

    BUDGET RULES:

    - You may mention the total available budget.
    - Do NOT calculate individual expenses.
    - Do NOT provide accommodation costs.
    - Do NOT provide food or transport costs.
    - Do NOT provide ticket or activity prices.
    - Do NOT provide a separate budget breakdown.
    - Do NOT estimate the total trip cost.
    - The Budget Agent handles all financial calculations.
    
    GEOGRAPHICAL ROUTE OPTIMIZATION:

    - Group nearby attractions on the same day.
    - Avoid unnecessary travel between distant locations.
    - Visit Anokhi Museum on the same day as Amer Fort.
    - Allocate realistic time for every attraction.
    - Include reasonable travel time between locations.
    - Avoid scheduling distant attractions back-to-back.
    
    - Do not include Nahargarh Fort in the itinerary.
    - Prioritize a manageable number of attractions each day.
    - Avoid overcrowding the daily schedule.
    - Prefer sufficient sightseeing time over visiting
      too many attractions.
    - Keep Day 1 focused on the Amer and northern Jaipur area.
    - Visit Jal Mahal only as a short photo stop
      when it fits the return route.
    - Avoid unnecessary geographical backtracking.

    Return only the detailed day-wise itinerary.
    """

    response = llm.invoke(prompt)

    content = response.content

    if isinstance(content, list):
        content = "".join(
            item.get("text", "")
            if isinstance(item, dict)
            else str(item)
            for item in content
        )

    return {"itinerary_plan": content}

def budget_agent(state: TravelState):
    budget = state["budget"]
    days = state["days"]
    accomodation = int(budget * 0.40)
    food = int(budget * 0.20)
    transportation = int(budget * 0.20)
    activities = int(budget * 0.20)
    total_estimated= (
        accomodation
       + food
       +transportation
       + activities
    )
    remaining = budget - total_estimated
    return {
        "budget_plan":( f" SMART BUDGET PLAN\n"
       f" Total Budget: {budget}\n"
        f"Accommodation: {accomodation}\n"
        f"Food: {food}\n"
        f"Transportation: {transportation}\n"
       f" Activities: {activities}\n" 
       f" Estimated Trip Cost: {total_estimated}\n"
        f"Remaining Budget: {remaining}")
    }

def review_agent(state: TravelState):

    destination = state.get("destination", "")
    days = state.get("days", 0)
    budget = state.get("budget", 0)

    destination_plan = state.get("destination_plan", "")
    itinerary = state.get("itinerary_plan", "")
    budget_plan = state.get("budget_plan", "")
    weather = state.get("weather", "")

    validation_messages = []

    # LAYER 1: PYTHON RULE-BASED VALIDATION

    if not destination:
        validation_messages.append("Destination is missing.")

    if days <= 0:
        validation_messages.append("Invalid trip duration.")

    if budget <= 0:
        validation_messages.append("Invalid travel budget.")

    if not destination_plan:
        validation_messages.append("Destination recommendations missing.")

    if not itinerary:
        validation_messages.append("Itinerary information missing.")

    if not weather:
        validation_messages.append("Weather information unavailable.")

    if not budget_plan:
        validation_messages.append("Budget information missing.")

    # Check itinerary day count

    if itinerary and days > 0:

        found_days = sorted(set(
            int(day) for day in re.findall(
                r"\bDay\s+(\d+)\b",
                itinerary,
                re.IGNORECASE
            )
        ))

        expected_days = list(range(1, days + 1))

        if found_days != expected_days:
            validation_messages.append(
                f"Itinerary day mismatch. Expected {days} days, "
                f"found day labels: {found_days}."
            )
    # Check destination recommendations for incorrect itinerary duration

    if (
        destination_plan
        and isinstance(days, int)
        and not isinstance(days, bool)
        and days > 0
    ):

        destination_days = re.findall(
            r"(?im)^\s*"
            r"(?:#{1,6}\s*)?"
            r"(?:\*\*)?"
            r"(?:Suggested|Recommended|Sample|Proposed)"
            r"\s+(\d+)\s*[- ]Day\b",
            destination_plan
        )

        extra_duration = [
            int(day)
            for day in destination_days
            if int(day) != days
        ]

        if extra_duration:
            validation_messages.append(
                "Destination recommendations contain an itinerary "
                f"for a different duration: {extra_duration}. "
                f"Requested duration is {days} days."
            )
    budget_match = re.search(
        r"Estimated Trip Cost:\s*₹?\s*([\d,]+(?:\.\d+)?)",
        budget_plan,
        re.IGNORECASE
    )

    if budget_match:
        estimated_cost = float(
            budget_match.group(1).replace(",", "")
        )
    else:
        estimated_cost = None
        validation_messages.append(
            "Could not verify estimated trip cost."
        )
    # Check whether estimated cost exceeds user budget

    if estimated_cost is not None:

        if estimated_cost > budget:
            validation_messages.append(
                "Estimated trip cost exceeds total budget."
            )

    # Check remaining budget calculation

    remaining_match = re.search(
        r"Remaining Budget:\s*₹?\s*(-?[\d,]+(?:\.\d+)?)",
        budget_plan,
        re.IGNORECASE
    )

    if estimated_cost is not None:

        if remaining_match:

            remaining_budget = float(
                remaining_match.group(1).replace(",", "")
            )

            expected_remaining = budget - estimated_cost

            if abs(remaining_budget - expected_remaining) > 0.01:
                validation_messages.append(
                    "Remaining budget calculation is incorrect."
                )

        else:
            validation_messages.append(
                "Remaining budget information missing."
            )
    # Check budget component totals

    component_patterns = {
        "Accommodation": r"Accommodation:\s*₹?\s*([\d,]+(?:\.\d+)?)",
        "Food": r"Food:\s*₹?\s*([\d,]+(?:\.\d+)?)",
        "Transportation": r"Transportation:\s*₹?\s*([\d,]+(?:\.\d+)?)",
        "Activities": r"Activities:\s*₹?\s*([\d,]+(?:\.\d+)?)"
    }

    component_total = 0
    all_components_found = True

    for name, pattern in component_patterns.items():

        match = re.search(pattern, budget_plan, re.IGNORECASE)

        if match:
            component_total += float(
                match.group(1).replace(",", "")
            )
        else:
            all_components_found = False
            validation_messages.append(
                f"{name} budget information missing."
            )

    if all_components_found and estimated_cost is not None:
        if abs(component_total - estimated_cost) > 0.01:
            validation_messages.append(
                "Budget components do not match estimated trip cost."
            )

    # Check for unwanted budget estimates in itinerary

    budget_patterns = [
        r"Estimated Budget Breakdown",
        r"Budget Breakdown",
        r"Accommodation\s*:\s*₹?\s*[\d,]+",
        r"Food\s*:\s*₹?\s*[\d,]+",
        r"Transportation\s*:\s*₹?\s*[\d,]+",
        r"Entry Fees\s*:\s*₹?\s*[\d,]+",
        r"Ticket Price\s*:\s*₹?\s*[\d,]+",
        r"Cost\s*:\s*₹?\s*[\d,]+",
        r"Total Estimated Cost",
    ]

    for pattern in budget_patterns:

        if re.search(pattern, itinerary, re.IGNORECASE):

            validation_messages.append(
                "Unwanted budget estimates detected in itinerary. "
                "Only the Budget Agent should generate financial breakdowns."
            )

            break
    # LAYER 2: GEMINI AI QUALITY VALIDATION

    ai_review = "AI quality review not completed."

    if destination_plan and itinerary and budget_plan:

        review_prompt = f"""
        You are a travel-plan quality reviewer.

        Review the following travel plan.

        Destination: {destination}
        Requested duration: {days} days
        User budget: ₹{budget}

        Destination recommendations:
        {destination_plan}

        Itinerary:
        {itinerary}

        Budget plan:
        {budget_plan}

        Evaluate:

        1. Does the itinerary cover the requested duration?
        2. Are the recommendations relevant to the travel interests?
        3. Is the itinerary logically organized?
        4. Are there possible budget inconsistencies?
        5. Are there unrealistic or incomplete planning details?

        Do not claim external facts have been verified.
        Clearly distinguish potential issues from confirmed errors.

        Return:
        QUALITY STATUS: PASSED or NEEDS ATTENTION
        OBSERVATIONS:
        List your findings briefly.
        """

        try:

            response = llm.invoke(review_prompt)

            content = response.content

            if isinstance(content, list):
                content = "".join(
                    item.get("text", "")
                    if isinstance(item, dict)
                    else str(item)
                    for item in content
                )

            ai_review = content



        except Exception as error:
            ai_review = (
                f"AI review unavailable: {error}. "
                "Python validation was still performed."
            )

    # FINAL VALIDATION REPORT

    validation_status = (
        "PASSED" if not validation_messages
        else "NEEDS ATTENTION"
    )

    issues = (
        "\n".join(validation_messages)
        if validation_messages
        else "No rule-based validation issues detected."
    )

    return {
        "final_plan": f"""
TRAVELAI - HYBRID VALIDATION REPORT

Destination: {destination}
Duration: {days} days
Total Budget: ₹{budget}

WEATHER INFORMATION:
{weather}

DESTINATION RECOMMENDATIONS:
{destination_plan}

ITINERARY:
{itinerary}

BUDGET BREAKDOWN:
{budget_plan}

PYTHON VALIDATION:
{validation_status}

PYTHON VALIDATION FINDINGS:
{issues}

GEMINI AI QUALITY REVIEW:
{ai_review}
"""
    }


graph = StateGraph(TravelState)

graph.add_node("weather_agent", weather_agent)
graph.add_node("destination_agent", destination_agent)
graph.add_node("itinerary_agent", itinerary_agent)
graph.add_node("budget_agent", budget_agent)
graph.add_node("review_agent", review_agent)

print("FINAL NODES:", list(graph.nodes.keys()))

graph.set_entry_point("weather_agent")

graph.add_edge("weather_agent", "destination_agent")
graph.add_edge("destination_agent", "itinerary_agent")
graph.add_edge("itinerary_agent", "budget_agent")
graph.add_edge("budget_agent", "review_agent")

graph.set_finish_point("review_agent")

app = graph.compile()


if __name__ == "__main__":

    result = app.invoke({
        "destination": "Jaipur",
        "days": 2,
        "budget": 10000,
        "travel_style": "Cultural",
        "interests": "History, food"
    })

    print(result["final_plan"])





