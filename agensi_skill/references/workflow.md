
# TravelAI Workflow Architecture

TravelAI uses a multi-agent workflow powered by LangGraph.

## Agent Execution Sequence

1. Weather Agent
   - Retrieves weather information for the selected destination.

2. Destination Agent
   - Recommends relevant destinations and attractions.

3. Itinerary Agent
   - Creates a day-wise travel itinerary.
   - Groups nearby attractions where possible.

4. Budget Agent
   - Calculates the estimated travel expenses.
   - Organizes the budget into categories.

5. Review Agent
   - Validates the generated travel plan.
   - Checks budget consistency and missing information.
   - Provides an AI quality review when available.

## Execution Flow

Weather Agent
      ↓
Destination Agent
      ↓
Itinerary Agent
      ↓
Budget Agent
      ↓
Review Agent
      ↓
Final Travel Plan

## Backend Integration

The workflow is exposed through a FastAPI backend.

- Endpoint: POST /plan
- Input: Destination, days, budget, travel style, interests
- Output: Generated travel plan

The FastAPI backend invokes the compiled LangGraph application.
