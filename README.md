# ✈️ TravelAI – Multi-Agent AI Travel Planning System

TravelAI is an AI-powered travel planning system that uses a multi-agent architecture to generate personalized travel plans based on user preferences, budget, destination, and trip duration.

The project uses **LangGraph** to coordinate specialized AI agents and **Google Gemini** to support intelligent travel planning and itinerary generation.

## 📌 Project Overview

TravelAI automates the travel planning process through a coordinated workflow of specialized agents.

The system generates a structured travel plan that includes:

- Weather information
- Destination recommendations
- Day-wise travel itinerary
- Budget breakdown
- Python-based validation
- Gemini AI quality review

## ✨ Key Features

- **Multi-Agent Architecture:** Five specialized agents work together through LangGraph.
- **Personalized Planning:** Generates travel plans using destination, budget, interests, and travel style.
- **Weather Information:** Integrates Open-Meteo for weather-related information.
- **Budget Analysis:** Provides a structured budget breakdown.
- **Hybrid Validation:** Combines Python rule-based validation with Gemini AI quality review.
- **REST API:** Provides travel planning functionality through FastAPI.
- **Interactive Interface:** Uses Streamlit for user interaction.

## 🤖 Multi-Agent Architecture

TravelAI uses a five-agent workflow coordinated through LangGraph.

### Agent Workflow

1. **Weather Agent:** Retrieves weather-related information.
2. **Destination Agent:** Provides destination recommendations.
3. **Itinerary Agent:** Generates a day-wise travel itinerary.
4. **Budget Agent:** Analyzes and organizes the estimated travel budget.
5. **Review Agent:** Evaluates the generated plan using Python validation and Gemini AI quality review.

### Workflow Sequence

Weather Agent → Destination Agent → Itinerary Agent → Budget Agent → Review Agent → Final Travel Plan

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| AI Model | Google Gemini |
| Multi-Agent Framework | LangGraph |
| Backend Framework | FastAPI |
| Frontend Framework | Streamlit |
| Weather Integration | Open-Meteo |
| API Server | Uvicorn |
| Testing Framework | Python unittest |
| Deployment Platform | Render |
| Version Control | Git and GitHub |

## 📂 Project Structure

```text
TravelAI/
│
├── app.py
├── api.py
├── script4.py
├── test_review_agent.py
├── requirements.txt
├── README.md
│
├── agensi_skill/
│   ├── SKILL.md
│   ├── scripts/
│   │   ├── validate_input.py
│   │   └── call_travelai_api.py
│   └── references/
│       ├── workflow.md
│       └── output-format.md
│
└── .claude/
    └── skills/
        └── travelai/
            ├── SKILL.md
            ├── scripts/
            └── references/
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/vaibhavbatham13-code/TravelAI.git
```

### 2. Navigate to the Project Directory

```bash
cd TravelAI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project directory and configure your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_api_key
```

Keep your API key private. Never commit API keys or other sensitive credentials to a public repository.

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

### 7. Run the FastAPI Backend Locally

```bash
uvicorn api:app --reload
```

The local API documentation will be available at:

```text
http://127.0.0.1:8000/docs
```

## 🌐 API Documentation

TravelAI provides a REST API through FastAPI.

### Live Backend

https://travelai-api-cjjx.onrender.com

### Swagger API Documentation

https://travelai-api-cjjx.onrender.com/docs

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend status |
| GET | `/health` | Health check |
| POST | `/plan` | Generate a travel plan |

### Example API Request

**Endpoint:**

```text
POST /plan
```

**JSON Request:**

```json
{
  "destination": "Jaipur",
  "days": 2,
  "budget": 10000,
  "travel_style": "cultural",
  "interests": "history, food"
}
```

### Example cURL Request

```bash
curl -X POST \
  "https://travelai-api-cjjx.onrender.com/plan" \
  -H "Content-Type: application/json" \
  -d '{
    "destination": "Jaipur",
    "days": 2,
    "budget": 10000,
    "travel_style": "cultural",
    "interests": "history, food"
  }'
```

### API Response

The API returns a generated travel plan containing:

- Weather information
- Destination recommendations
- Day-wise itinerary
- Budget breakdown
- Python validation results
- Gemini AI quality review

## 🧪 Testing and Quality Assurance

TravelAI includes unit testing and hybrid validation to improve the reliability of generated travel plans.

### Unit Testing

The Review Agent is tested using Python's built-in `unittest` framework.

Run the test suite:

```bash
python -m unittest test_review_agent -v
```

### Current Test Results

| Metric | Result |
|---|---:|
| Total Test Cases | 20 |
| Passed | 20 |
| Failed | 0 |
| Execution Time | 0.062 seconds |
| Test Status | PASSED |

The complete test discovery run also passed 22 tests.

### Validation Layers

**1. Python Rule-Based Validation**

- Checks required travel information.
- Validates itinerary duration.
- Checks budget calculations.
- Detects incorrect destination itinerary durations.

**2. Gemini AI Quality Review**

- Evaluates itinerary relevance.
- Reviews planning quality.
- Identifies potential budget inconsistencies.
- Highlights feasibility concerns.

### Compilation Check

```bash
python -m py_compile app.py script4.py api.py test_review_agent.py
```

## 🚀 Deployment

The TravelAI backend is deployed using Render.

### Live Backend

https://travelai-api-cjjx.onrender.com

### API Documentation

https://travelai-api-cjjx.onrender.com/docs

### Deployment Configuration

| Configuration | Details |
|---|---|
| Hosting Platform | Render |
| Backend Framework | FastAPI |
| ASGI Server | Uvicorn |
| Source Code Repository | GitHub |
| Deployment Branch | main |

### Environment Variables

Configure the following environment variable in Render:

```env
GOOGLE_API_KEY=your_google_api_key
```

Never expose API keys or other sensitive credentials in public repositories.

## 🧩 Agensi Skill

TravelAI includes an Agensi Skill that allows compatible AI agent environments to interact with the TravelAI API.

### Skill Structure

- `agensi_skill/SKILL.md` — Skill instructions
- `agensi_skill/scripts/validate_input.py` — Input validation
- `agensi_skill/scripts/call_travelai_api.py` — TravelAI API integration
- `agensi_skill/references/workflow.md` — Agent workflow documentation
- `agensi_skill/references/output-format.md` — Output format guidelines

## 🧠 Claude Code Skill

A Claude Code Skill is also available in the repository under:

```text
.claude/skills/travelai/
```

The skill provides instructions and scripts for validating travel inputs and interacting with the TravelAI backend.

### Skill Package

The repository includes a downloadable skill package:

[Download TravelAI Claude Skill ZIP](./TravelAI-Claude-Skill.zip)

The package contains:

- `SKILL.md`
- `references/workflow.md`
- `references/output-format.md`
- `scripts/validate_input.py`
- `scripts/call_travelai_api.py`

### Backend Configuration

The skill uses the deployed TravelAI API by default.

The API URL can be customized through the `TRAVELAI_API_URL` environment variable.

Default API endpoint:

```text
https://travelai-api-cjjx.onrender.com/plan
```

For local development on Windows PowerShell:

```powershell
$env:TRAVELAI_API_URL="http://127.0.0.1:8000/plan"
```

## 🔮 Future Scope

The following improvements can be explored in future versions of TravelAI:

- **Real-Time Flight Integration:** Integrate flight search APIs for travel options.
- **Hotel Booking Integration:** Provide hotel recommendations and booking support.
- **Advanced Weather Forecasting:** Include detailed weather forecasts for travel dates.
- **Interactive Maps:** Integrate maps for location visualization and route planning.
- **Multilingual Support:** Support multiple languages for a wider audience.
- **Enhanced Agent Collaboration:** Improve coordination and communication between specialized AI agents.
- **Personalized Recommendations:** Improve recommendations using user preferences and travel history.
- **Improved Budget Optimization:** Develop smarter budget allocation and cost optimization features.

---

**Developed as an AI-powered multi-agent travel planning project.**