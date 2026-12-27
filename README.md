# \# TravelAI

# \### Multi-Agent AI Travel Planning System

# 

# \## 📌 Project Overview

# 

# TravelAI is a multi-agent AI-powered travel planning system designed to generate personalized travel plans based on user preferences, travel duration, destination, and budget.

# 

# The system uses \*\*LangGraph\*\* to coordinate multiple specialized AI agents that collaborate to generate travel recommendations, create day-wise itineraries, estimate travel expenses, and review the overall quality of the generated travel plan.

# 

# TravelAI integrates a \*\*FastAPI backend\*\*, \*\*Streamlit frontend\*\*, and \*\*Google Gemini\*\* to provide an interactive and intelligent travel planning experience.

# 

# The project also incorporates Python-based rule validation and AI-powered quality assessment to improve the reliability and consistency of generated travel plans.

# 

# \## ✨ Key Features

# 

# \- \*\*Multi-Agent Architecture:\*\* Uses five specialized AI agents coordinated through LangGraph.

# \- \*\*Weather Information:\*\* Retrieves weather information to support travel planning.

# \- \*\*Destination Recommendations:\*\* Suggests attractions and experiences based on user preferences.

# \- \*\*Personalized Itinerary:\*\* Generates day-wise travel plans according to the requested duration.

# \- \*\*Budget Planning:\*\* Estimates accommodation, food, transportation, and activity expenses.

# \- \*\*Hybrid Validation:\*\* Combines Python rule-based validation with Gemini AI quality review.

# \- \*\*REST API:\*\* Provides travel planning functionality through a FastAPI backend.

# \- \*\*Cloud Deployment:\*\* Backend is deployed on Render.

# 

# \## 🛠️ Technology Stack

# 

# | Category | Technologies |

# |---|---|

# | Programming Language | Python |

# | AI and Agent Frameworks | LangChain, LangGraph, Google Gemini |

# | Backend | FastAPI, Uvicorn |

# | Frontend | Streamlit |

# | External APIs | Open-Meteo API |

# | Testing | Python unittest, Rule-based validation |

# | Deployment | Render, GitHub |

# | Development Tools | PyCharm, Git, GitHub |

# 

# \## 🧠 Multi-Agent Architecture

# 

# TravelAI uses a multi-agent architecture built with LangGraph. Five specialized AI agents collaborate through a shared state to generate a complete travel plan.

# 

# \### Agent Workflow

# 

# 1\. \*\*Weather Agent\*\*

# &#x20;  - Retrieves weather information for the selected destination.

# &#x20;  - Provides weather context for travel planning.

# 

# 2\. \*\*Destination Agent\*\*

# &#x20;  - Recommends tourist attractions and destinations.

# &#x20;  - Considers user interests and travel preferences.

# 

# 3\. \*\*Itinerary Agent\*\*

# &#x20;  - Generates a day-wise travel itinerary.

# &#x20;  - Organizes activities according to the requested trip duration.

# 

# 4\. \*\*Budget Agent\*\*

# &#x20;  - Estimates accommodation, food, transportation, and activity expenses.

# &#x20;  - Calculates total estimated trip cost and remaining budget.

# 

# 5\. \*\*Review Agent\*\*

# &#x20;  - Performs Python-based rule validation.

# &#x20;  - Uses Google Gemini for AI-powered quality review.

# &#x20;  - Generates a final travel plan validation report.

# 

# \### Agent Execution Flow

# 

# ```text

# Weather Agent

# &#x20;     ↓

# Destination Agent

# &#x20;     ↓

# Itinerary Agent

# &#x20;     ↓

# Budget Agent

# &#x20;     ↓

# Review Agent

# &#x20;     ↓

# Final Travel Plan

# ```

# 

# The workflow is coordinated using LangGraph StateGraph with shared state.

# 

# \## ⚙️ Installation and Setup

# 

# \### 1. Clone the Repository

# 

# ```bash

# git clone https://github.com/vaibhavbatham13-code/TravelAI.git

# ```

# 

# \### 2. Navigate to the Project Directory

# 

# ```bash

# cd TravelAI

# ```

# 

# \### 3. Create a Virtual Environment

# 

# ```bash

# python -m venv venv

# ```

# 

# \### 4. Activate Virtual Environment

# 

# Windows PowerShell:

# 

# ```powershell

# .\\venv\\Scripts\\Activate.ps1

# ```

# 

# \### 5. Install Dependencies

# 

# ```bash

# pip install -r requirements.txt

# ```

# 

# \### 6. Configure Environment Variables

# 

# Configure your Google Gemini API key as an environment variable.

# 

# Example `.env` file:

# 

# ```env

# GOOGLE\_API\_KEY=your\_google\_api\_key

# ```

# 

# Never upload your actual API key to GitHub.

# 

# \*\*Note:\*\* Ensure the application loads the `.env` file locally, if using this configuration method.

# 

# \### 7. Run the Application

# 

# Start the Streamlit frontend:

# 

# ```bash

# streamlit run app.py

# ```

# 

# For the FastAPI backend, open another terminal:

# 

# ```bash

# uvicorn api:app --reload

# ```

# 

# \## 🌐 API Documentation

# 

# TravelAI provides a REST API using FastAPI.

# 

# \### Live API

# 

# \- \*\*Base URL:\*\* https://travelai-api-cjjx.onrender.com

# \- \*\*Interactive API Documentation:\*\* https://travelai-api-cjjx.onrender.com/docs

# 

# \### Available Endpoints

# 

# | Method | Endpoint | Description |

# |---|---|---|

# | GET | `/` | API welcome endpoint |

# | GET | `/health` | Health check |

# | POST | `/plan` | Generate a travel plan |

# 

# \### Example API Request

# 

# ```json

# {

# &#x20; "destination": "Jaipur",

# &#x20; "days": 2,

# &#x20; "budget": 10000,

# &#x20; "travel\_style": "cultural",

# &#x20; "interests": "history, food"

# }

# ```

# 

# \### Example cURL Request

# 

# ```bash

# curl -X POST \\

# &#x20; "https://travelai-api-cjjx.onrender.com/plan" \\

# &#x20; -H "Content-Type: application/json" \\

# &#x20; -d '{

# &#x20;   "destination": "Jaipur",

# &#x20;   "days": 2,

# &#x20;   "budget": 10000,

# &#x20;   "travel\_style": "cultural",

# &#x20;   "interests": "history, food"

# &#x20; }'

# ```

# 

# \### API Response

# 

# The API returns a generated travel plan containing:

# 

# \- Weather information

# \- Destination recommendations

# \- Day-wise itinerary

# \- Budget breakdown

# \- Python validation results

# \- Gemini AI quality review

# 

# \## 🧪 Testing and Quality Assurance

# 

# TravelAI includes unit testing and hybrid validation to improve the reliability of generated travel plans.

# 

# \### Unit Testing

# 

# The Review Agent is tested using Python's built-in `unittest` framework.

# 

# Run the test suite:

# 

# ```bash

# python -m unittest test\_review\_agent -v

# ```

# 

# \
### Current Test Results

| Metric | Result |
|---|---:|
| Total Test Cases | 20 |
| Passed | 20 |
| Failed | 0 |
| Execution Time | 0.062 seconds |
| Test Status | PASSED |


# \### Validation Layers

# 

# \*\*1. Python Rule-Based Validation\*\*

# 

# \- Checks required travel information.

# \- Validates itinerary duration.

# \- Checks budget calculations.

# \- Detects incorrect destination itinerary durations.

# 

# \*\*2. Gemini AI Quality Review\*\*

# 

# \- Evaluates itinerary relevance.

# \- Reviews planning quality.

# \- Identifies potential budget inconsistencies.

# \- Highlights feasibility concerns.

# 

# \### Compilation Check

# 

# ```bash

# python -m py\_compile app.py script4.py api.py test\_review\_agent.py

# ```

# 

# \## 🚀 Deployment

# 

# The TravelAI backend is deployed using Render.

# 

# \### Live Backend

# 

# https://travelai-api-cjjx.onrender.com

# 

# \### API Documentation

# 

# https://travelai-api-cjjx.onrender.com/docs

# 

# \### Deployment Configuration

# 

# | Configuration | Details |

# |---|---|

# | Hosting Platform | Render |

# | Backend Framework | FastAPI |

# | ASGI Server | Uvicorn |

# | Source Code Repository | GitHub |

# | Deployment Branch | development |

# 

# \### Environment Variables

# 

# Configure the following environment variable in Render:

# 

# ```env

# GOOGLE\_API\_KEY=your\_google\_api\_key

# ```

# 

# Never expose API keys or other sensitive credentials in public repositories.

# 

# \## 🔮 Future Scope

# 

# The following improvements can be explored in future versions of TravelAI:

# 

# \- \*\*Real-Time Flight Integration:\*\* Integrate flight search APIs for travel options.

# \- \*\*Hotel Booking Integration:\*\* Provide hotel recommendations and booking support.

# \- \*\*Advanced Weather Forecasting:\*\* Include detailed weather forecasts for travel dates.

# \- \*\*Interactive Maps:\*\* Integrate maps for location visualization and route planning.

# \- \*\*Multilingual Support:\*\* Support multiple languages for a wider audience.

# \- \*\*Enhanced Agent Collaboration:\*\* Improve coordination and communication between specialized AI agents.

# \- \*\*Personalized Recommendations:\*\* Improve recommendations using user preferences and travel history.

# \- \*\*Improved Budget Optimization:\*\* Develop smarter budget allocation and cost optimization features.

# 

# \---

# 

# \*\*Developed as an AI-powered multi-agent travel planning project.\*\*

## Agensi Skill

TravelAI includes an Agensi Skill that allows compatible AI agent environments to interact with the TravelAI API.

### Skill Structure

- `agensi_skill/SKILL.md` — Skill instructions
- `agensi_skill/scripts/validate_input.py` — Input validation
- `agensi_skill/scripts/call_travelai_api.py` — TravelAI API integration
- `agensi_skill/references/workflow.md` — Agent workflow documentation
- `agensi_skill/references/output-format.md` — Output format guidelines

A Claude Code skill is also available under `.claude/skills/travelai/`.




