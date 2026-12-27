---
name: travelai
description: AI-powered multi-agent travel planning skill. Generates personalized travel plans using the TravelAI FastAPI backend and its five-agent LangGraph workflow.
---

# TravelAI — Multi-Agent Travel Planner

## 1. Purpose

TravelAI generates personalized travel plans by connecting to a FastAPI backend powered by a five-agent LangGraph architecture.

The skill must use the actual backend response. Never fabricate travel plans or claim that an API request succeeded when it did not.

## 2. Required User Inputs

Collect these five inputs:

1. `destination`: Destination city or location.
2. `days`: Number of travel days (1–30).
3. `budget`: Total budget as a positive integer.
4. `travel_style`: Preferred travel style.
5. `interests`: User's travel interests.

If any required information is missing, ask the user for it before making the API request.

## 3. Input Validation

Validate all five inputs before calling the backend.

Follow the validation rules implemented in `scripts/validate_input.py`:

- Destination must be a string containing at least 2 characters.
- Days must be an integer between 1 and 30.
- Budget must be a positive integer.
- Travel style must be a non-empty string.
- Interests must be a non-empty string.

Reject invalid inputs and clearly explain what needs to be corrected.



## 4. Backend Configuration

The TravelAI backend is hosted on Render.

Base URL:

https://travelai-api-cjjx.onrender.com

Endpoint:

POST /plan

Complete endpoint:

https://travelai-api-cjjx.onrender.com/plan

### API URL Configuration

By default, the skill uses the deployed TravelAI Render backend.

The API URL can be customized using the TRAVELAI_API_URL environment variable.

Default configuration:

TRAVELAI_API_URL=https://travelai-api-cjjx.onrender.com/plan

For local development:

$env:TRAVELAI_API_URL="http://127.0.0.1:8000/plan"

This allows the skill to communicate with either the deployed backend or a locally running TravelAI API.

### JSON Request Format

Send a JSON request with this structure:

{
  "destination": "Jaipur",
  "days": 3,
  "budget": 15000,
  "travel_style": "Cultural",
  "interests": "History, food"
}

Use the user's actual inputs instead of the example values.

## 5. Execution Instructions

Use the Python API execution script to communicate with the TravelAI backend.

Script location:

${CLAUDE_SKILL_DIR}/scripts/call_travelai_api.py

Execute the script using the following command structure:

```bash
python "${CLAUDE_SKILL_DIR}/scripts/call_travelai_api.py" \
  --destination "DESTINATION" \
  --days DAYS \
  --budget BUDGET \
  --travel-style "TRAVEL_STYLE" \
  --interests "INTERESTS"
```

Replace all placeholders with the user's actual travel inputs.

Execution procedure:

1. Collect all five required inputs.
2. Validate the inputs using the documented validation rules
3. ${CLAUDE_SKILL_DIR}/scripts/call_travelai_api.py
4. Wait for the script to complete.
5. Check whether execution succeeded.
6. Extract the JSON response.
7. Present the returned `travel_plan` to the user.

The script sends an HTTP POST request to the configured TravelAI backend.

Do not claim that a travel plan was generated unless the script returns a successful response.

## 6. Multi-Agent Workflow

The backend executes the following LangGraph workflow:

1. Weather Agent — Retrieves weather information.
2. Destination Agent — Recommends destinations and attractions.
3. Itinerary Agent — Generates a day-wise itinerary.
4. Budget Agent — Estimates and organizes travel expenses.
5. Review Agent — Performs rule-based validation and AI quality review when available.

The agents communicate through the shared TravelState managed by LangGraph.

The skill must not independently claim to execute these agents. The backend is responsible for their execution.

## 7. API Response Handling

### Successful Response

The backend returns:

```json
{
  "destination": "Jaipur",
  "days": 3,
  "travel_plan": "Generated travel plan..."
}
```

Extract and display the `travel_plan` returned by the backend.

### Validation Error — HTTP 422

Explain that the submitted travel information is invalid and show the available validation details.

### AI Service Error — HTTP 503

Explain that the AI service daily quota may have been exceeded and suggest trying again after the quota resets.

### Other Errors

If the backend is unavailable, times out, or returns another error:

- Inform the user that the request could not be completed.
- Do not invent a successful response.
- Suggest trying again later.

## 8. Output Format

Present the generated travel plan in a readable structure:

1. Trip Overview
2. Weather Information
3. Recommended Attractions
4. Day-wise Itinerary
5. Budget Summary
6. Review and Recommendations

Follow `references/output-format.md` for the detailed output structure.

Preserve the actual information returned by the backend. Do not invent missing weather readings, attractions, prices, or validation results.

## 9. Workflow Reference

Follow `references/workflow.md` for the multi-agent execution sequence and backend architecture.

## 10. Important Rules

- Use actual user-provided travel information.
- Validate inputs before sending requests.
- Use the configured backend endpoint.
- Do not fabricate API responses.
- Do not expose API credentials or secrets.
- Clearly communicate backend errors.
- Preserve the generated travel plan's meaning and details.

