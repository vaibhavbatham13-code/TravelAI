
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from langchain_google_genai.chat_models import GoogleRateLimitError
from agensi_skill.scripts.validate_input import validate_travel_input
from script4 import app as travel_graph


app = FastAPI(
    title="TravelAI API",
    description="Hybrid Multi-Agent AI Travel Planning System",
    version="1.0.0"
)


class TravelRequest(BaseModel):
    destination: str = Field(min_length=2)
    days: int = Field(ge=1, le=30)
    budget: int = Field(gt=0)
    travel_style: str
    interests: str


@app.get("/")
def home():
    return {
        "message": "TravelAI API is running successfully!",
        "status": "active"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}



@app.post("/plan")
def generate_travel_plan(request: TravelRequest):

    input_data = {
        "destination": request.destination,
        "days": request.days,
        "budget": request.budget,
        "travel_style": request.travel_style,
        "interests": request.interests
    }

    validation = validate_travel_input(input_data)

    if not validation["valid"]:
        raise HTTPException(
            status_code=422,
            detail=validation["errors"]
        )

    try:
        result = travel_graph.invoke(input_data)

        return {
            "destination": request.destination,
            "days": request.days,
            "travel_plan": result["final_plan"]
        }

    except GoogleRateLimitError as e:
        raise HTTPException(
            status_code=503,
            detail="AI service daily quota exceeded. Please try again after the quota resets."
        ) from e
