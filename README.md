# TravelBuddy AI

A multi-agent travel assistant built with LangGraph and Streamlit.

## Features
- Travel-only chat with streaming replies and saved history
- Location, food, weather and budget agents
- Day-wise trip planner with PDF download and saved trips
- Live 7-day forecast (Open-Meteo) and places map (OpenStreetMap)

## Architecture
```mermaid
graph LR
  UI[Streamlit] --> R[TravelBuddy router]
  R --> L[Location agent]
  R --> F[Food agent]
  R --> W[Weather agent]
  R --> B[Budget agent]
  UI --> P[Trip planner]
```

## Run
    pip install -r requirements.txt
    # copy .env.example to .env and add your key
    streamlit run app.py

## Test
    python -m pytest
