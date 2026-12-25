
# TravelAI – System Architecture

## 1. System Overview

TravelAI is a multi-agent AI-powered travel planning system designed to generate personalized travel plans using specialized AI agents.

The system uses LangGraph to coordinate five AI agents through a shared state. Each agent performs a specific task and contributes to the final travel plan.

### Main Components

1. **Frontend:** Streamlit provides the user interface.
2. **Backend:** FastAPI handles API requests and responses.
3. **Agent Orchestration:** LangGraph manages agent execution and shared state.
4. **AI Model:** Google Gemini generates intelligent travel recommendations and reviews.
5. **Weather Service:** Open-Meteo provides weather information.
6. **Validation Layer:** Python rules and Gemini AI review the generated travel plan.

## 2. High-Level Architecture

```text
             USER
               |
               v
        STREAMLIT FRONTEND
               |
               v
          FASTAPI BACKEND
               |
               v
        LANGGRAPH WORKFLOW
               |
               v
          SHARED STATE
               |
               v
          WEATHER AGENT
               |
               v
        DESTINATION AGENT
               |
               v
         ITINERARY AGENT
               |
               v
          BUDGET AGENT
               |
               v
          REVIEW AGENT
               |
               v
        FINAL TRAVEL PLAN
               |
               v
             USER
```

## 3. Architecture Design

TravelAI follows a sequential multi-agent architecture.

Each agent receives relevant information from the shared state, performs its assigned task, and contributes its output to the next stage.

The final output combines weather information, destination recommendations, itinerary planning, budget estimation, and quality validation.
```

## 4. Multi-Agent Workflow

TravelAI consists of five specialized AI agents.

### 4.1 Weather Agent

**Responsibility:**
- Retrieves weather information for the selected destination.
- Provides temperature and humidity information.
- Supplies weather context for travel planning.

**Technology:** Open-Meteo API and Python.

### 4.2 Destination Agent

**Responsibility:**
- Recommends tourist attractions.
- Identifies cultural and historical highlights.
- Considers user interests and travel preferences.

**Technology:** Google Gemini and LangChain.

### 4.3 Itinerary Agent

**Responsibility:**
- Generates a day-wise travel itinerary.
- Organizes activities according to the requested duration.
- Structures travel activities into daily schedules.

**Technology:** Google Gemini and LangChain.

### 4.4 Budget Agent

**Responsibility:**
- Estimates accommodation expenses.
- Calculates food expenses.
- Estimates transportation and activity costs.
- Calculates total estimated trip cost and remaining budget.

**Technology:** Google Gemini and Python.

### 4.5 Review Agent

**Responsibility:**
- Checks required travel information.
- Validates itinerary duration.
- Checks budget calculations.
- Detects inconsistencies in destination recommendations.
- Performs AI-powered quality assessment.
- Generates the final validation report.

**Technology:** Python rule-based validation and Google Gemini.

## 5. Agent Execution Sequence

The agents execute in the following sequence:

1. Weather Agent
2. Destination Agent
3. Itinerary Agent
4. Budget Agent
5. Review Agent

Each agent contributes its output to the shared workflow state.


## 6. LangGraph StateGraph

TravelAI uses LangGraph StateGraph to coordinate the execution of its five specialized agents.

The graph defines the workflow structure and controls the sequence in which agents execute.

### Graph Construction

The workflow consists of:

- **State Definition:** Defines the shared data structure used by agents.
- **Nodes:** Each agent is represented as a graph node.
- **Edges:** Define the execution sequence between agents.
- **Compilation:** The graph is compiled into an executable application.

### Workflow Sequence

```text
START
  |
  v
Weather Agent
  |
  v
Destination Agent
  |
  v
Itinerary Agent
  |
  v
Budget Agent
  |
  v
Review Agent
  |
  v
END
```
## 7. Shared State Management

TravelAI uses a shared state to exchange information between agents.

The shared state maintains relevant travel information throughout the workflow.


### TravelState Schema

The workflow uses a Python TypedDict named `TravelState` to define the shared state structure.

| Field | Data Type | Purpose |
|---|---|---|
| destination | str | Selected travel destination |
| days | int | Requested travel duration |
| budget | int | User's total travel budget |
| travel_style | str | Preferred travel style |
| interests | str | User's travel interests |
| weather | str | Weather information |
| destination_plan | str | Destination recommendations |
| itinerary_plan | str | Generated itinerary |
| budget_plan | str | Estimated budget breakdown |
| final_plan | str | Final reviewed travel plan |

All five agents use this shared state to access relevant travel information and contribute their outputs to the workflow.


## 8. Graph Construction and Execution

TravelAI uses LangGraph's StateGraph to construct and execute its multi-agent workflow.

### 8.1 Graph Initialization

The graph is initialized using the TravelState schema.

```python
graph = StateGraph(TravelState)
```

### 8.2 Agent Node Registration

Five specialized agents are registered as graph nodes:

- weather_agent
- destination_agent
- itinerary_agent
- budget_agent
- review_agent

### 8.3 Execution Flow

The Weather Agent is configured as the entry point.

The agents are connected through sequential edges:

```text
Weather Agent
      |
      v
Destination Agent
      |
      v
Itinerary Agent
      |
      v
Budget Agent
      |
      v
Review Agent
      |
      v
     END
```

The Review Agent is configured as the finish point.

### 8.4 Graph Compilation

The workflow is compiled into an executable application:

```python
app = graph.compile()
```

The compiled application executes the defined multi-agent workflow.


## 9. Data Flow

TravelAI follows a sequential data flow in which each agent processes travel information and contributes to the shared workflow state.

### 9.1 User Input

The user provides the following information:

- Destination
- Number of travel days
- Total budget
- Travel style
- Personal interests

### 9.2 Agent Processing

1. **Weather Agent:** Retrieves weather information for the selected destination.
2. **Destination Agent:** Generates destination and attraction recommendations.
3. **Itinerary Agent:** Creates a day-wise travel itinerary.
4. **Budget Agent:** Estimates travel expenses and calculates the budget breakdown.
5. **Review Agent:** Validates the generated travel plan and performs quality assessment.

### 9.3 Final Output

After the Review Agent completes its processing, the workflow produces the final travel plan.

The final output is stored in the `final_plan` field of the shared `TravelState`.

### 9.4 Data Flow Summary

```text
User Input
    |
    v
Shared TravelState
    |
    v
Weather Information
    |
    v
Destination Recommendations
    |
    v
Day-wise Itinerary
    |
    v
Budget Estimation
    |
    v
Review and Validation
    |
    v
Final Travel Plan
```


## 10. Validation and Quality Assurance

TravelAI implements a hybrid validation architecture combining Python rule-based validation and Google Gemini AI-powered quality assessment.

### 10.1 Python Rule-Based Validation

The Review Agent performs deterministic checks on the generated travel plan.

These checks include:

- Required travel information validation.
- Itinerary day-count validation.
- Destination recommendation duration validation.
- Estimated trip cost verification.
- Total estimated cost versus user budget validation.
- Remaining budget calculation verification.
- Budget component total verification.
- Detection of unwanted budget estimates inside the itinerary.

### 10.2 Gemini AI Quality Validation

Google Gemini performs an additional qualitative assessment of the travel plan.

The AI review evaluates:

- Whether the itinerary covers the requested duration.
- Relevance of destination recommendations.
- Logical organization of the itinerary.
- Potential budget inconsistencies.
- Unrealistic or incomplete planning details.

The AI review distinguishes potential issues from confirmed errors and does not claim that external facts have been independently verified.

### 10.3 Final Validation Report

The Review Agent combines the available information into a final report containing:

- Destination and trip details.
- Weather information.
- Destination recommendations.
- Generated itinerary.
- Budget breakdown.
- Python validation status and findings.
- Gemini AI quality review.

The report is returned through the `final_plan` field of `TravelState`.

### 10.4 Validation Status

The Python validation status is determined by the presence or absence of rule-based validation findings.

- PASSED: No rule-based validation issues were detected.
- NEEDS ATTENTION: One or more rule-based validation issues were detected.

Gemini AI quality findings are included separately in the report.

### 10.5 Automated Testing

The project includes unit tests for the Review Agent to check important validation scenarios and help prevent regressions.

### 10.6 Quality Assurance Goal

The objective is to produce travel plans that are structured, duration-aware, budget-consistent, and aligned with the user's travel requirements.
