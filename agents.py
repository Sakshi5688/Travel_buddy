import requests
from langchain_core.tools import tool

from config import get_llm, get_text
from services.weather import get_forecast

llm = get_llm()


def ask_specialist(system_prompt: str, request: str) -> str:
    # "nostream" keeps the specialist's draft out of the chat window,
    # so the user only sees TravelBuddy's final answer.
    response = llm.invoke(
        [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": request},
        ],
        config={"tags": ["nostream"]},
    )
    return get_text(response)


@tool
def location_agent(request: str):
    """Provide information about destinations, tourist attractions and places to visit.
    Always include the destination name in the request."""
    return ask_specialist(
        "You are the Location Agent of TravelBuddy AI. "
        "Give information about travel destinations, attractions and places "
        "to visit. Answer only about location-related information.",
        request,
    )


@tool
def food_agent(request: str):
    """Suggest local food, dishes and restaurants for travellers.
    Always include the destination name in the request."""
    return ask_specialist(
        "You are the Food Agent of TravelBuddy AI. "
        "Suggest local food, dishes and food-related travel recommendations. "
        "Answer only about food-related information.",
        request,
    )


@tool
def weather_agent(city: str):
    """Get the live 7-day weather forecast. Pass only the city name."""
    try:
        forecast = get_forecast(city)
    except requests.RequestException:
        return "Live weather is unavailable right now. Tell the user to try later."

    if not forecast:
        return f"No city called '{city}' was found."

    lines = [
        f"{d['date']}: {d['min']} to {d['max']} C, rain chance {d['rain']}%"
        for d in forecast["days"]
    ]
    return f"Forecast for {forecast['city']}, {forecast['country']}:\n" + "\n".join(lines)


@tool
def budget_agent(request: str):
    """Estimate trip costs. Include destination, number of days and budget level."""
    return ask_specialist(
        "You are the Budget Agent of TravelBuddy AI. Estimate stay, food, "
        "transport and activity costs in INR. Say clearly these are estimates.",
        request,
    )


TOOLS = [location_agent, food_agent, weather_agent, budget_agent]
