import uuid

import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

import database as db
import ui
from config import get_text
from services.maps import build_map, locate_places
from services.pdf import make_pdf
from services.weather import get_forecast

st.set_page_config(page_title="TravelBuddy AI", page_icon="✈️", layout="wide")

st.markdown(ui.CSS + ui.HERO, unsafe_allow_html=True)


@st.cache_resource
def load_graph():
    from graph import build_graph

    return build_graph()


try:
    graph = load_graph()
except Exception as error:
    st.error(f"Could not start TravelBuddy: {error}")
    st.stop()


db.init_db()


@st.cache_data(ttl=1800, show_spinner=False)
def cached_forecast(city):
    return get_forecast(city)


@st.cache_data(show_spinner=False)
def cached_points(places, city):
    return locate_places(places, city)


def new_chat():
    st.session_state.thread_id = str(uuid.uuid4())


def open_chat(thread_id):
    st.session_state.thread_id = thread_id


if "thread_id" not in st.session_state:
    new_chat()
    st.session_state.plan = None

config = {"configurable": {"thread_id": st.session_state.thread_id}}

# ---------- Sidebar ----------
with st.sidebar:
    st.header("Your trip")
    destination = st.text_input("Destination", placeholder="e.g. Jaipur").strip()
    days = st.slider("Days", 1, 14, 3)
    budget = st.selectbox("Budget", ["Budget", "Mid-range", "Luxury"])
    interests = st.multiselect(
        "Interests",
        ["History", "Food", "Nature", "Adventure", "Shopping", "Nightlife"],
    )

    if st.button("🗺️ Plan my trip", type="primary"):
        if not destination:
            st.warning("Enter a destination first.")
        else:
            try:
                from planner import create_plan

                with st.spinner("Planning your trip..."):
                    st.session_state.plan = create_plan(destination, days, budget, interests)
                st.balloons()
                st.toast("Your trip plan is ready! Open the Itinerary tab.", icon="🎉")
            except Exception as error:
                st.error(f"Could not create the plan: {error}")

    st.divider()
    st.subheader("Saved trips")
    for trip_id, title in db.list_trips():
        if st.button(title, key=f"trip-{trip_id}"):
            st.session_state.plan = db.load_trip(trip_id)

    st.subheader("Chats")
    st.button("➕ New chat", on_click=new_chat)
    for thread_id, title in db.list_chats()[:8]:
        st.button(title, key=f"chat-{thread_id}", on_click=open_chat, args=(thread_id,))

plan = st.session_state.plan
chat_tab, plan_tab, map_tab, weather_tab = st.tabs(
    ["💬 Chat", "📅 Itinerary", "🗺️ Map", "🌦️ Weather"]
)


def stream_reply(user_text):
    inputs = {"messages": [{"role": "user", "content": user_text}]}

    for chunk, metadata in graph.stream(inputs, config, stream_mode="messages"):
        if metadata.get("langgraph_node") == "travel_buddy":
            text = get_text(chunk)
            if text:
                yield text


# ---------- Chat ----------
with chat_tab:
    quick_prompt = None

    if destination:
        col1, col2, col3 = st.columns(3)
        if col1.button("📍 Top places"):
            quick_prompt = f"What are the top places to visit in {destination}?"
        if col2.button("🍛 Local food"):
            quick_prompt = f"What local food should I try in {destination}?"
        if col3.button("🌦️ This week's weather"):
            quick_prompt = f"What is the weather in {destination} this week?"

    messages_box = st.container()
    if not graph.get_state(config).values.get("messages"):
        st.markdown(ui.WELCOME, unsafe_allow_html=True)

    with messages_box:
        for message in graph.get_state(config).values.get("messages", []):
            text = get_text(message)
            if message.type in ("human", "ai") and text:
                role = "user" if message.type == "human" else "assistant"
                with st.chat_message(role):
                    st.markdown(text)

    prompt = st.chat_input("Ask me anything about travel...") or quick_prompt

    if prompt:
        db.save_chat(st.session_state.thread_id, prompt)
        with messages_box:
            with st.chat_message("user"):
                st.markdown(prompt)
            with st.chat_message("assistant"):
                try:
                    st.write_stream(stream_reply(prompt))
                except Exception as error:
                    st.error(f"Something went wrong: {error}")
                    st.caption("Click 'New chat' and try again.")

# ---------- Itinerary ----------
with plan_tab:
    if not plan:
        st.info("Fill in the sidebar and click 'Plan my trip'.")
    else:
        st.subheader(f"Trip to {plan['destination']}")
        st.markdown(ui.stats_html(plan), unsafe_allow_html=True)
        st.write(plan["summary"])
        st.markdown(ui.itinerary_html(plan), unsafe_allow_html=True)

        st.subheader("Estimated budget per person")
        st.markdown(ui.budget_html(plan["budget"]), unsafe_allow_html=True)
        st.caption("AI estimate, check real prices.")

        left, right = st.columns(2)
        left.download_button(
            "📄 Download PDF", make_pdf(plan), "trip-plan.pdf", "application/pdf"
        )
        if right.button("💾 Save trip"):
            db.save_trip(plan)
            st.rerun()

# ---------- Map ----------
with map_tab:
    if not plan:
        st.info("Create a trip plan to see its places on a map.")
    else:
        names = list(dict.fromkeys(p for day in plan["days"] for p in day["places"]))[:12]
        with st.spinner("Finding places on the map..."):
            points = cached_points(tuple(names), plan["destination"])
        if points:
            st_folium(build_map(points), height=500, use_container_width=True, returned_objects=[])
            st.caption(f"Showing {len(points)} of {len(names)} places.")
        else:
            st.warning("Could not locate these places right now.")

# ---------- Weather ----------
with weather_tab:
    city = destination or (plan["destination"] if plan else "")
    if not city:
        st.info("Enter a destination to see the forecast.")
    else:
        try:
            forecast = cached_forecast(city)
        except Exception:
            forecast = None

        if not forecast:
            st.warning(f"No forecast available for '{city}'.")
        else:
            st.subheader(f"{forecast['city']}, {forecast['country']}")
            st.markdown(ui.weather_html(forecast["days"]), unsafe_allow_html=True)
            chart = pd.DataFrame(forecast["days"]).set_index("date")[["max", "min"]]
            st.line_chart(chart)
            st.caption("Weather data by Open-Meteo.com")