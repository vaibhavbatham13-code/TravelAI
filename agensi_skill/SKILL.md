
---
name: travelai
description: AI-powered multi-agent travel planning skill. Generates personalized travel plans using the TravelAI FastAPI backend and its five-agent LangGraph workflow.
---

# TravelAI — Multi-Agent Travel Planner

## 1. Purpose

TravelAI is an AI-powered multi-agent travel planning system.

It generates personalized travel plans based on the user's destination, travel duration, budget, travel style, and interests.

The skill communicates with the TravelAI FastAPI backend, which executes a five-agent LangGraph workflow.

The skill must collect user inputs, validate them, call the backend, and present the generated travel plan.

## 2. Required User Inputs

Collect the following five inputs before making an API request:

1. `destination`: User's preferred travel destination.
2. `days`: Number of days for the trip.
3. `budget`: Total travel budget in INR.
4. `travel_style`: Preferred travel style.
5. `interests`: User's travel interests.

If any required information is missing, ask the user for it before making the API request.

Use the user's actual inputs instead of example values.

## 3. Input Validation

Validate all five inputs before calling the backend.

Follow the validation rules implemented in `scripts/validate_input.py`:

- Destination must be a string containing at least 2 characters.
- Days must be an integer between 1 and 30.
- Budget must be a positive integer.
- Travel style must be a non-empty string.
- Interests must be a non-empty string.

Reject invalid inputs and clearly explain what needs to be corrected.

Do not make an API request when validation fails.

## 4. Backend Configuration

The TravelAI backend is hosted on Render.

**Base URL:**

`https://travelai-api-cjjx.onrender.com`

**Endpoint:**

`POST /plan`

**Complete endpoint:**

`https://travelai-api-cjjx.onrender.com/plan`

### API URL Configuration

By default, the skill uses the deployed TravelAI Render backend.

The API URL can be customized using the `TRAVELAI_API_URL` environment variable.

**Default configuration:**

```bash
TRAVELAI_API_URL=https://travelai-api-cjjx.onrender.com/plan
```

**For local development:**

```powershell
$env:TRAVELAI_API_URL="http://127.0.0.1:8000/plan"
```

This allows the skill to communicate with either the deployed backend or a locally running TravelAI API.

### JSON Request Format

Send a JSON request with this structure:

```json
{
  "destination": "Jaipur",
  "days": 3,
  "budget": 15000,
  "travel_style": "Cultural",
  "interests": "History, food"
}
```

Use the user's actual inputs instead of the example values.

## 5. Execution Instructions

Use the Python API execution script to communicate with the TravelAI backend.

**Script location:**

`${CLAUDE_SKILL_DIR}/scripts/call_travelai_api.py`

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

### Execution Procedure

1. Collect all five required inputs.
2. Validate the inputs using the documented validation rules.
3. Execute `scripts/call_travelai_api.py`.
4. Wait for the script to complete.
5. Check whether execution succeeded.
6. Extract the JSON response.
7. Present the returned `travel_plan` to the user.

The script sends an HTTP POST request to the configured TravelAI backend.

Do not claim that a travel plan was generated unless the script returns a successful response.

If the backend returns an error, explain the error clearly without fabricating a travel plan.

## 6. Multi-Agent Workflow

The backend executes the following LangGraph workflow:

1. **Weather Agent** — Retrieves weather information.
2. **Destination Agent** — Recommends destinations and attractions.
3. **Itinerary Agent** — Generates a day-wise itinerary.
4. **Budget Agent** — Estimates and organizes travel expenses.
5. **Review Agent** — Performs rule-based validation and AI quality review when available.

The agents communicate through the shared `TravelState` managed by LangGraph.

The skill must not independently claim to execute these agents. The backend is responsible for their execution.

## 7. Output Instructions

Present the returned travel plan in a clear, organized, and user-friendly format.

Include the following information whenever it is available in the API response:

- Destination overview.
- Weather information.
- Recommended attractions.
- Day-wise itinerary.
- Estimated budget and expenses.
- Travel recommendations.
- Review or validation results.

Preserve the information returned by the backend.

Do not invent missing API response fields, prices, weather information, or recommendations.

If the backend response is incomplete, clearly communicate which information is unavailable.

## 8. Error Handling

Handle backend errors appropriately.

- **400:** Explain that the request contains invalid information.
- **422:** Explain the input validation issue.
- **503:** Explain that the AI service or its quota is temporarily unavailable.
- **500:** Explain that an internal backend error occurred.
- **Connection error:** Explain that the backend could not be reached.

Never fabricate a successful response when the API request fails.

## 9. Important Instructions

- Always collect all five required inputs.
- Always validate inputs before execution.
- Use the configured `TRAVELAI_API_URL`.
- Execute the provided Python API script.
- Do not bypass the backend workflow.
- Do not fabricate API responses or travel plans.
- Present the actual returned travel plan.
- Clearly communicate backend errors and service limitations.
