"""Find places with OpenStreetMap and draw them on a Folium map."""
import html
import time

import folium
import requests

SEARCH_URL = "https://nominatim.openstreetmap.org/search"
HEADERS = {"User-Agent": "TravelBuddyAI-student-project/1.0"}


def locate(query):
    response = requests.get(
        SEARCH_URL,
        params={"q": query, "format": "json", "limit": 1},
        headers=HEADERS,
        timeout=10,
    )
    response.raise_for_status()
    results = response.json()
    if not results:
        return None
    return float(results[0]["lat"]), float(results[0]["lon"])


def locate_places(places, city):
    points = []
    for name in places:
        try:
            position = locate(f"{name}, {city}")
        except requests.RequestException:
            position = None
        if position:
            points.append({"name": name, "lat": position[0], "lon": position[1]})
        time.sleep(1)  # Nominatim allows at most 1 request per second
    return points


def build_map(points):
    travel_map = folium.Map(location=[points[0]["lat"], points[0]["lon"]], zoom_start=12)
    for point in points:
        folium.Marker(
            [point["lat"], point["lon"]],
            popup=html.escape(point["name"]),
            tooltip=html.escape(point["name"]),
        ).add_to(travel_map)
    if len(points) > 1:
        travel_map.fit_bounds([[p["lat"], p["lon"]] for p in points])
    return travel_map
