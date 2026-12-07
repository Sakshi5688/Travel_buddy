"""Trip planner agent: returns a structured day-wise plan with a budget."""
from pydantic import BaseModel, Field

from config import get_llm


class Day(BaseModel):
    day: int
    title: str
    morning: str
    afternoon: str
    evening: str
    food: str
    places: list[str] = Field(description="Exact names of real places visited this day")


class Budget(BaseModel):
    stay: int
    food: int
    transport: int
    activities: int


class TripPlan(BaseModel):
    destination: str
    summary: str
    days: list[Day]
    budget: Budget = Field(description="Whole-trip estimate in INR for one person")


def create_plan(destination, days, budget_level, interests):
    planner = get_llm().with_structured_output(TripPlan, method="json_schema", strict=True)
    plan = planner.invoke(
        f"Plan a {days}-day trip to {destination} on a {budget_level.lower()} budget. "
        f"Interests: {', '.join(interests) or 'general sightseeing'}. "
        "Estimate costs in INR for one person, excluding travel to the destination."
    )
    return plan.model_dump()
