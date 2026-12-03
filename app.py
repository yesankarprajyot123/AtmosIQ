import os
import json
from pathlib import Path

import requests
import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from google import genai


# =====================================================
# 1. CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AtmosIQ | AI Weather Intelligence",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "").strip()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()

GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"
CURRENT_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


# =====================================================
# 2. SESSION STATE
# =====================================================

DEFAULTS = {
    "location_results": [],
    "weather_data": None,
    "forecast_data": None,
    "selected_location": None,
    "ai_report": None,
    "agent_report": None,
    "agent_analysis": None,
    "activity_results": None,
    "city_comparison": None,
    "chat_history": [],
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# 3. UI DESIGN
# =====================================================

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #071421, #102638);
        color: #F2F7FA;
    }
    .block-container {
        max-width: 1500px;
        padding: 1.5rem 2rem 3rem 2rem;
    }
    .hero {
        background: linear-gradient(115deg, #0B2033 0%, #123B56 55%, #075B69 100%);
        border: 1px solid #24516A;
        border-radius: 20px;
        padding: 28px 30px;
        margin: 4px 0 22px 0;
        box-shadow: 0 12px 35px rgba(0,0,0,.22);
    }
    .eyebrow {
        color: #42D6D0;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .hero h1 {
        font-size: clamp(30px, 4vw, 48px);
        line-height: 1.08;
        margin: 0 0 10px 0;
        color: #F4FBFF !important;
    }
    .hero p {
        color: #B8D2E2;
        font-size: 15px;
        max-width: 680px;
        margin: 0;
    }
    .section-heading {
        color: #DDF6FF;
        font-size: 19px;
        font-weight: 700;
        margin: 8px 0 4px 0;
    }
    div[data-testid="stDataFrame"], div[data-testid="stPlotlyChart"] {
        background: #102638;
        border: 1px solid #244A60;
        border-radius: 14px;
        padding: 6px;
    }
    h1, h2, h3, h4 {
        color: #EAFBFF !important;
    }
    [data-testid="stSidebar"] {
        background: #102638 !important;
        border-right: 1px solid #28516A;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span {
        color: #EAFBFF !important;
    }
    [data-testid="stMetric"] {
        background: #173247 !important;
        border: 1px solid #28516A;
        border-radius: 15px;
        padding: 18px;
        min-width: 0;
    }
    [data-testid="stMetricLabel"] {
        color: #A9C5D8 !important;
    }
    [data-testid="stMetricValue"] {
        color: #FFFFFF !important;
        font-size: clamp(20px, 3vw, 30px);
    }
    .stButton > button {
        background: #12B8A6 !important;
        color: #061B27 !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        min-height: 44px;
    }
    .stButton > button:hover {
        background: #42D6C5 !important;
        color: #061B27 !important;
    }
    .ai-panel {
        background: #173247;
        border: 1px solid #12B8A6;
        border-radius: 15px;
        padding: 22px;
        margin-top: 12px;
    }
    .footer {
        text-align: center;
        color: #A9C5D8;
        padding: 20px;
    }

    /* Dark theme for Streamlit chat input and fixed bottom area */
    [data-testid="stBottom"],
    [data-testid="stBottomBlockContainer"] {
        background-color: #071421 !important;
    }
    [data-testid="stBottomBlockContainer"] {
        border-top: 1px solid #28516A !important;
    }
    [data-testid="stChatInput"] {
        background-color: #102638 !important;
        border: 1px solid #12B8A6 !important;
        border-radius: 12px !important;
    }
    [data-testid="stChatInput"] > div {
        background-color: #102638 !important;
        border-radius: 12px !important;
    }
    [data-testid="stChatInput"] textarea {
        background-color: transparent !important;
        color: #F2F7FA !important;
        caret-color: #12B8A6 !important;
    }
    [data-testid="stChatInput"] textarea::placeholder {
        color: #A9C5D8 !important;
    }
    [data-testid="stChatInput"] button {
        background-color: #12B8A6 !important;
        color: #061B27 !important;
    }
    [data-testid="stChatInput"] button:hover {
        background-color: #42D6C5 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =====================================================
# 4. LOCATION SEARCH — INDIA
# =====================================================

def search_indian_locations(query):
    """Find matching Indian locations using OpenWeather Geocoding API."""
    if not OPENWEATHER_API_KEY:
        raise ValueError("OPENWEATHER_API_KEY is missing from your .env file.")

    response = requests.get(
        GEOCODING_URL,
        params={
            "q": f"{query},IN",
            "limit": 10,
            "appid": OPENWEATHER_API_KEY,
        },
        timeout=20,
    )
    response.raise_for_status()

    results = response.json()

    # Keep only results identified as India.
    return [
        item for item in results
        if item.get("country") == "IN"
        and "lat" in item
        and "lon" in item
    ]


def format_location(location):
    """Create a readable label for a geocoding result."""
    parts = [location.get("name", "Unknown location")]
    if location.get("state"):
        parts.append(location["state"])
    parts.append("India")
    return ", ".join(parts)


# =====================================================
# 5. WEATHER API — COORDINATE BASED
# =====================================================

def get_weather(latitude, longitude):
    response = requests.get(
        CURRENT_WEATHER_URL,
        params={
            "lat": latitude,
            "lon": longitude,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric",
        },
        timeout=20,
    )
    response.raise_for_status()
    return response.json()


def get_forecast(latitude, longitude):
    response = requests.get(
        FORECAST_URL,
        params={
            "lat": latitude,
            "lon": longitude,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric",
        },
        timeout=20,
    )
    response.raise_for_status()
    return response.json()


# =====================================================
# WEATHER ALERT AND RISK MONITORING ENGINE
# =====================================================

def generate_weather_alerts(weather, forecast):
    """
    Create transparent project-rule alerts from current weather
    and the available forecast. These are not official warnings.
    """
    alerts = []

    temperature = weather.get("temperature")
    humidity = weather.get("humidity")

    if temperature is not None and float(temperature) >= 38:
        alerts.append({
            "level": "High",
            "title": "High temperature",
            "detail": f"Current temperature is {float(temperature):.1f}°C, at or above the configured 38°C threshold.",
            "advice": "Stay hydrated, seek shade, and avoid strenuous activity during the hottest part of the day."
        })

    if humidity is not None and float(humidity) >= 75:
        alerts.append({
            "level": "Moderate",
            "title": "High humidity",
            "detail": f"Current humidity is {float(humidity):.0f}%, at or above the configured 75% threshold.",
            "advice": "Stay hydrated and take breaks in a cool, well-ventilated place."
        })

    if forecast is not None and not forecast.empty:
        maximum_rain = float(forecast["Rain_Probability"].max())
        if maximum_rain >= 70:
            alerts.append({
                "level": "High",
                "title": "High forecast rain probability",
                "detail": (
                    f"The maximum rain probability among the available "
                    f"three-hour forecast intervals is {maximum_rain:.0f}%."
                ),
                "advice": "Check the latest local forecast before travelling and consider carrying rain protection."
            })

    return alerts


# =====================================================
# MULTI-CITY COMPARISON
# =====================================================

def compare_indian_cities(city_names):
    """Fetch current weather for up to four Indian cities for comparison."""
    comparison_rows = []

    for city_name in city_names[:4]:
        matches = search_indian_locations(city_name.strip())
        if not matches:
            comparison_rows.append({
                "City": city_name.strip(),
                "Temperature (°C)": None,
                "Feels Like (°C)": None,
                "Humidity (%)": None,
                "Wind Speed (m/s)": None,
                "Condition": "Location not found",
            })
            continue

        location = matches[0]
        raw_weather = get_weather(location["lat"], location["lon"])
        current = extract_weather_data(raw_weather)

        comparison_rows.append({
            "City": format_location(location),
            "Temperature (°C)": current["temperature"],
            "Feels Like (°C)": current["feels_like"],
            "Humidity (%)": current["humidity"],
            "Wind Speed (m/s)": current["wind_speed"],
            "Condition": current["condition"],
        })

    return pd.DataFrame(comparison_rows)


# =====================================================
# 6. EXTRACT CURRENT WEATHER
# =====================================================

def extract_weather_data(data):
    weather_items = data.get("weather", [])
    main_data = data.get("main", {})
    wind_data = data.get("wind", {})

    if not weather_items or not main_data:
        raise ValueError("The weather API returned incomplete current-weather data.")

    return {
        "city": data.get("name", "Selected location"),
        "temperature": main_data.get("temp"),
        "feels_like": main_data.get("feels_like"),
        "humidity": main_data.get("humidity"),
        "wind_speed": wind_data.get("speed", 0),
        "pressure": main_data.get("pressure"),
        "condition": weather_items[0].get("description", "Unknown").title(),
        "visibility": data.get("visibility", 0) / 1000,
    }


# =====================================================
# 7. PROCESS FIVE-DAY FORECAST
# =====================================================

def process_forecast(data):
    records = []

    for item in data.get("list", []):
        main_data = item.get("main", {})
        if not main_data:
            continue

        records.append(
            {
                "Date": pd.to_datetime(item["dt_txt"]).date(),
                "Temperature": main_data.get("temp"),
                "Humidity": main_data.get("humidity"),
                "Rain Probability": item.get("pop", 0) * 100,
            }
        )

    df = pd.DataFrame(records)
    if df.empty:
        return df

    daily = (
        df.groupby("Date")
        .agg(
            Min_Temperature=("Temperature", "min"),
            Max_Temperature=("Temperature", "max"),
            Average_Temperature=("Temperature", "mean"),
            Average_Humidity=("Humidity", "mean"),
            Rain_Probability=("Rain Probability", "max"),
        )
        .reset_index()
    )

    return daily.head(5)


# =====================================================
# 8. GEMINI CLIENT AND AI REPORT
# =====================================================

def get_gemini_client():
    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is missing from your .env file.")
    return genai.Client(api_key=GEMINI_API_KEY)


def call_gemini(prompt):
    client = get_gemini_client()
    interaction = client.interactions.create(
        model=GEMINI_MODEL,
        input=prompt,
    )

    answer = getattr(interaction, "output_text", None)
    if not answer:
        raise ValueError("Gemini returned no text response.")
    return answer


def generate_ai_report(weather, forecast):
    forecast_records = forecast.to_dict(orient="records")

    prompt = f"""
You are AtmosIQ, an intelligent weather assistant.

Analyze only the weather data supplied below.

CURRENT WEATHER:
{json.dumps(weather, indent=2, default=str)}

FIVE-DAY FORECAST:
{json.dumps(forecast_records, indent=2, default=str)}

Write a report with:
1. Current Weather Overview
2. Five-Day Forecast Summary
3. Temperature Analysis
4. Rain Probability Analysis
5. Practical Recommendations
6. Final Summary

Rules:
- Use only the supplied data. Do not invent values or conditions.
- Clearly distinguish current weather from forecast information.
- Rain probability is the maximum probability among available three-hour
  forecast intervals for that date. It is not a guarantee of rain.
- Use simple English and mention forecast uncertainty.
- Do not present this as an official weather warning.
"""
    return call_gemini(prompt)


# =====================================================
# 9. WEATHEROS AI AGENT — DECISION ENGINE + GEMINI
# =====================================================

def analyze_weather_with_agent(weather, forecast):
    """Apply transparent project-defined rules to current and forecast data."""
    alerts = []
    recommendations = []

    temperature = weather.get("temperature")
    humidity = weather.get("humidity")

    # These are illustrative application thresholds, not official warnings.
    if temperature is not None and temperature >= 38:
        alerts.append("High temperature threshold reached (38°C or above).")
        recommendations.append(
            "Take heat precautions, drink water, and avoid strenuous outdoor activity."
        )

    if humidity is not None and humidity >= 75:
        alerts.append("High humidity threshold reached (75% or above).")
        recommendations.append(
            "Stay hydrated and take breaks in a cool, comfortable place."
        )

    if forecast is not None and not forecast.empty:
        max_rain = forecast["Rain_Probability"].max()
        if pd.notna(max_rain) and max_rain >= 70:
            alerts.append(
                "High forecast rain-probability threshold reached (70% or above)."
            )
            recommendations.append(
                "Consider carrying an umbrella and checking updated local conditions."
            )

    if not alerts:
        alerts.append("No alert was triggered by the configured project rules.")
        recommendations.append(
            "Continue monitoring the latest weather and forecast information."
        )

    return {"alerts": alerts, "recommendations": recommendations}


def generate_agent_explanation(weather, forecast, agent_analysis):
    """Ask Gemini to explain the Python decision engine's results."""
    forecast_records = forecast.to_dict(orient="records")
    prompt = f"""
You are the AtmosIQ AI Weather Agent. Explain the Python analysis below.

CURRENT WEATHER DATA:
{json.dumps(weather, indent=2, default=str)}

AVAILABLE FORECAST DATA:
{json.dumps(forecast_records, indent=2, default=str)}

PYTHON DECISION ENGINE ALERTS:
{json.dumps(agent_analysis['alerts'], indent=2)}

PYTHON DECISION ENGINE RECOMMENDATIONS:
{json.dumps(agent_analysis['recommendations'], indent=2)}

Instructions:
1. Explain which project rules were triggered and why, using supplied values.
2. Explain the recommendations in simple, practical language.
3. Clearly distinguish current conditions from forecast conditions.
4. Do not invent values or claim these are official meteorological warnings.
5. These are illustrative AtmosIQ thresholds, not official alert standards.
6. Rain_Probability is the maximum probability among available three-hour
   forecast intervals for each date, not a full-day probability.
7. Keep the explanation concise and mention forecast uncertainty.
"""
    return call_gemini(prompt)


# =====================================================
# SMART ACTIVITY RECOMMENDATION ENGINE
# =====================================================

def recommend_activity(forecast, activity):
    """
    Give a simple forecast-based activity recommendation.
    Thresholds are project heuristics, not official safety standards.
    Uses the first available daily forecast row.
    """
    if forecast is None or forecast.empty:
        return {
            "status": "Insufficient forecast data",
            "score": None,
            "reasons": ["No forecast data is available for this location."],
            "advice": "Load forecast data before making an activity recommendation."
        }

    day = forecast.iloc[0]
    temperature = float(day["Average_Temperature"])
    humidity = float(day["Average_Humidity"])
    rain_probability = float(day["Rain_Probability"])

    temperature_ranges = {
        "Cycling": (18, 32),
        "Walking": (15, 35),
        "Outdoor trip": (18, 33),
    }
    low_temp, high_temp = temperature_ranges.get(activity, (18, 32))

    score = 100
    reasons = []

    if temperature < low_temp:
        score -= 20
        reasons.append(f"Forecast temperature ({temperature:.1f}°C) is below the configured comfort range.")
    elif temperature > high_temp:
        score -= 30
        reasons.append(f"Forecast temperature ({temperature:.1f}°C) is above the configured comfort range.")
    else:
        reasons.append(f"Forecast temperature ({temperature:.1f}°C) is within the configured comfort range.")

    if rain_probability >= 70:
        score -= 45
        reasons.append(f"Rain probability is high at {rain_probability:.0f}%.")
    elif rain_probability >= 40:
        score -= 25
        reasons.append(f"Rain probability is moderate at {rain_probability:.0f}%.")
    else:
        reasons.append(f"Rain probability is relatively low at {rain_probability:.0f}%.")

    if humidity >= 85:
        score -= 20
        reasons.append(f"Humidity is high at {humidity:.0f}%.")
    elif humidity >= 70:
        score -= 10
        reasons.append(f"Humidity may feel uncomfortable at {humidity:.0f}%.")
    else:
        reasons.append(f"Humidity is {humidity:.0f}%.")

    score = max(0, min(100, score))

    if score >= 75:
        status = "Generally suitable"
        advice = "Conditions look generally suitable. Check the latest local forecast before leaving."
    elif score >= 50:
        status = "Use caution"
        advice = "Consider adjusting your plans and check conditions again closer to your activity."
    else:
        status = "Consider postponing"
        advice = "Consider postponing or choosing an indoor alternative if conditions remain similar."

    return {
        "status": status,
        "score": score,
        "reasons": reasons,
        "advice": advice,
        "forecast_date": str(day["Date"]),
        "temperature": temperature,
        "humidity": humidity,
        "rain_probability": rain_probability,
    }


# =====================================================
# 10. GEMINI WEATHER CHATBOT
# =====================================================

def answer_weather_question(question, weather, forecast, chat_history):
    forecast_records = forecast.to_dict(orient="records")
    recent_history = chat_history[-10:]

    conversation = "\n".join(
        f"{message['role'].upper()}: {message['content']}"
        for message in recent_history
    )

    prompt = f"""
You are AtmosIQ, a helpful weather chatbot.

SELECTED LOCATION: {weather['city']}

CURRENT WEATHER DATA:
{json.dumps(weather, indent=2, default=str)}

FIVE-DAY FORECAST DATA:
{json.dumps(forecast_records, indent=2, default=str)}

RECENT CONVERSATION:
{conversation if conversation else "No previous messages."}

USER'S NEW QUESTION:
{question}

Rules:
- Answer weather questions using only the supplied data.
- Never invent temperatures, rain chances, dates, or conditions.
- If the data is insufficient, say so clearly.
- Rain_Probability is the maximum probability among available three-hour
  intervals for that date. Do not describe it as a guarantee or the
  probability for the entire day.
- Distinguish current conditions from forecast information.
- Do not guarantee future weather.
- For unrelated questions, politely explain that you are AtmosIQ and
  can help with the weather data in this dashboard.
- Use simple, concise English.
"""
    return call_gemini(prompt)


# =====================================================
# 10. HEADER
# =====================================================

st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">AtmosIQ · AI Weather Intelligence</div>
        <h1>Built for Predictability.<br><span style="color:#63C7F5">Designed for Decisions.</span></h1>
        <p>Explore live weather, understand forecast trends, and get practical AI-powered insights for locations across India.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# =====================================================
# 11. SIDEBAR — SEARCH ANY INDIAN LOCATION
# =====================================================

with st.sidebar:
    st.title("🌦️ AtmosIQ")
    st.caption("INDIA WEATHER INTELLIGENCE")
    st.divider()

    st.markdown("### Search an Indian location")
    search_query = st.text_input(
        "City / town / location",
        placeholder="Example: Nagpur or Hyderabad",
        key="location_search_input",
    )

    if st.button("🔎 Search location", use_container_width=True):
        if not search_query.strip():
            st.warning("Enter a city or location name first.")
        else:
            try:
                with st.spinner("Searching Indian locations..."):
                    found_locations = search_indian_locations(search_query.strip())

                st.session_state.location_results = found_locations

                if found_locations:
                    st.success(f"Found {len(found_locations)} matching location(s).")
                else:
                    st.warning(
                        "No matching Indian location found. Try another spelling "
                        "or include the district/city name."
                    )
            except requests.exceptions.RequestException as error:
                st.error(f"Location search network/API error: {error}")
            except Exception as error:
                st.error(f"Location search failed: {type(error).__name__}: {error}")

    location_options = st.session_state.location_results

    if location_options:
        labels = [format_location(item) for item in location_options]
        selected_label = st.selectbox(
            "Select matching location",
            options=labels,
            key="selected_location_label",
        )
        selected_index = labels.index(selected_label)
        selected_location = location_options[selected_index]
        st.caption(
            f"Coordinates: {selected_location['lat']:.4f}, "
            f"{selected_location['lon']:.4f}"
        )
    else:
        selected_location = None
        st.info("Search for an Indian city to begin.")

    st.divider()
    st.markdown("### Platform Information")
    st.caption("Location: OpenWeather Geocoding API")
    st.caption("Weather: OpenWeather API")
    st.caption("AI: Google Gemini")
    st.caption("Analytics: Python + Pandas + Plotly")

    if OPENWEATHER_API_KEY:
        st.success("OpenWeather key loaded")
    else:
        st.error("OpenWeather key missing")

    if GEMINI_API_KEY:
        st.success("Gemini key loaded")
    else:
        st.warning("Gemini key missing")


# =====================================================
# 12. API KEY CHECK AND WEATHER FETCH
# =====================================================

if not OPENWEATHER_API_KEY:
    st.error("OpenWeather API key not found. Check your .env file.")
    st.stop()

st.subheader("Weather Search")
st.write(
    "Search for a city, town or supported location in India using the sidebar."
)

if selected_location is not None:
    if st.button(
        "🌤️ Get Weather Intelligence",
        type="primary",
        use_container_width=True,
    ):
        try:
            with st.spinner("Fetching live weather and forecast..."):
                latitude = selected_location["lat"]
                longitude = selected_location["lon"]

                current_raw = get_weather(latitude, longitude)
                forecast_raw = get_forecast(latitude, longitude)

                weather = extract_weather_data(current_raw)
                forecast = process_forecast(forecast_raw)

                if forecast.empty:
                    raise ValueError("Forecast data is empty.")

                weather["location_label"] = format_location(selected_location)
                weather["latitude"] = latitude
                weather["longitude"] = longitude

                st.session_state.weather_data = weather
                st.session_state.forecast_data = forecast
                st.session_state.selected_location = selected_location
                st.session_state.ai_report = None
                st.session_state.agent_report = None
                st.session_state.agent_analysis = None
                st.session_state.chat_history = []

            st.success(
                f"Weather data loaded for {format_location(selected_location)}!"
            )

        except requests.exceptions.HTTPError as error:
            st.error(f"Weather API returned an HTTP error: {error}")
            if getattr(error, "response", None) is not None:
                st.code(error.response.text[:1000])
        except requests.exceptions.RequestException as error:
            st.error(f"Network error: {error}")
        except Exception as error:
            st.error(f"Could not load weather: {type(error).__name__}: {error}")
else:
    st.info("Search and select an Indian location in the sidebar, then fetch its weather.")


# =====================================================
# 13. DISPLAY WEATHER DASHBOARD
# =====================================================

if st.session_state.weather_data is not None:
    weather = st.session_state.weather_data
    forecast = st.session_state.forecast_data

    st.divider()
    st.subheader("📍 Current Weather")
    st.caption(f"Location: {weather.get('location_label', weather['city'])}")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🌡️ Temperature", f"{weather['temperature']:.1f} °C")
    col2.metric("💧 Humidity", f"{weather['humidity']} %")
    col3.metric("💨 Wind Speed", f"{weather['wind_speed']} m/s")
    col4.metric("☁️ Condition", weather["condition"])

    with st.expander("Additional Weather Details"):
        detail1, detail2, detail3 = st.columns(3)
        detail1.metric("Feels Like", f"{weather['feels_like']:.1f} °C")
        detail2.metric("Pressure", f"{weather['pressure']} hPa")
        detail3.metric("Visibility", f"{weather['visibility']:.1f} km")

    # =================================================
    # WEATHER ALERTS AND RISK MONITORING
    # =================================================

    st.divider()
    st.subheader("🚨 Weather Alerts & Risk Monitoring")
    st.caption(
        "Alerts are generated from configurable project thresholds. "
        "They are informational and are not official meteorological warnings."
    )

    weather_alerts = generate_weather_alerts(weather, forecast)

    if weather_alerts:
        for alert in weather_alerts:
            if alert["level"] == "High":
                st.error(f"**{alert['title']}** — {alert['detail']}\n\n{alert['advice']}")
            else:
                st.warning(f"**{alert['title']}** — {alert['detail']}\n\n{alert['advice']}")
    else:
        st.success("No alerts were triggered by the current project rules.")

    st.divider()
    st.subheader("📅 Five-Day Weather Forecast")
    st.dataframe(
        forecast.round(1),
        use_container_width=True,
        hide_index=True,
    )

    st.divider()
    st.subheader("🌡️ Temperature Analytics")

    fig_temp = px.line(
        forecast,
        x="Date",
        y=["Min_Temperature", "Max_Temperature"],
        markers=True,
        title="Daily Minimum and Maximum Temperature",
    )
    fig_temp.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=60, b=20),
    )
    st.plotly_chart(fig_temp, use_container_width=True)

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.subheader("💧 Humidity Analytics")
        fig_humidity = px.bar(
            forecast,
            x="Date",
            y="Average_Humidity",
            title="Daily Average Humidity",
        )
        fig_humidity.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_humidity, use_container_width=True)

    with chart_col2:
        st.subheader("🌧️ Rain Probability")
        fig_rain = px.bar(
            forecast,
            x="Date",
            y="Rain_Probability",
            title="Maximum Forecast Rain Probability",
            labels={"Rain_Probability": "Probability (%)"},
        )
        fig_rain.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            yaxis_range=[0, 100],
        )
        st.plotly_chart(fig_rain, use_container_width=True)

    st.caption(
        "Daily rain probability represents the maximum probability among "
        "the available three-hour forecast intervals."
    )

    # =================================================
    # 14. GEMINI AI WEATHER REPORT
    # =================================================

    st.divider()
    # =================================================
    # MULTI-CITY WEATHER COMPARISON
    # =================================================

    st.divider()
    st.subheader("🗺️ Multi-City Weather Comparison")
    st.caption(
        "Compare current conditions in up to four Indian locations. "
        "Values are fetched live when you run the comparison."
    )

    comparison_input = st.text_input(
        "Enter city names separated by commas",
        placeholder="Hyderabad, Mumbai, Delhi, Bengaluru",
        key="atmosiq_comparison_input",
    )

    if st.button(
        "Compare Cities",
        use_container_width=True,
        key="atmosiq_compare_cities",
    ):
        requested_cities = [
            name.strip()
            for name in comparison_input.split(",")
            if name.strip()
        ]

        # Remove duplicate names while preserving the user's order.
        requested_cities = list(dict.fromkeys(requested_cities))

        if len(requested_cities) < 2:
            st.warning("Enter at least two different Indian city names.")
        elif len(requested_cities) > 4:
            st.warning("Compare up to four cities at a time.")
        else:
            try:
                with st.spinner("Fetching live weather for selected cities..."):
                    comparison_df = compare_indian_cities(requested_cities)
                    st.session_state.city_comparison = comparison_df
            except requests.exceptions.RequestException as error:
                st.error(f"Could not fetch comparison data: {error}")
            except Exception as error:
                st.error(f"Comparison failed: {type(error).__name__}: {error}")

    comparison_result = st.session_state.get("city_comparison")
    if comparison_result is not None:
        st.dataframe(
            comparison_result.round(1),
            use_container_width=True,
            hide_index=True,
        )

        valid_rows = comparison_result.dropna(subset=["Temperature (°C)"])
        if not valid_rows.empty:
            comparison_chart = px.bar(
                valid_rows,
                x="City",
                y="Temperature (°C)",
                color="City",
                title="Current Temperature Comparison",
            )
            comparison_chart.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                showlegend=False,
            )
            st.plotly_chart(comparison_chart, use_container_width=True)

    # =================================================
    # SMART ACTIVITY RECOMMENDATIONS
    # =================================================

    st.divider()
    st.subheader("🏃 Smart Activity Recommendations")
    st.caption(
        "Uses the first available daily forecast. Scores and thresholds are "
        "illustrative project rules, not official safety guidance."
    )

    activity_choice = st.selectbox(
        "Choose an activity",
        ["Cycling", "Walking", "Outdoor trip"],
        key="atmosiq_activity_choice",
    )

    if st.button(
        "Check Activity Suitability",
        use_container_width=True,
        key="check_activity_suitability",
    ):
        st.session_state.activity_results = recommend_activity(
            forecast, activity_choice
        )

    if st.session_state.get("activity_results"):
        result = st.session_state.activity_results
        st.markdown(f"### {result['status']}")
        if result.get("score") is not None:
            metric_col1, metric_col2, metric_col3 = st.columns(3)
            metric_col1.metric("Suitability score", f"{result['score']}/100")
            metric_col2.metric("Forecast temperature", f"{result['temperature']:.1f}°C")
            metric_col3.metric("Rain probability", f"{result['rain_probability']:.0f}%")
            st.caption(f"Forecast date: {result['forecast_date']}")
        for reason in result["reasons"]:
            st.write(f"• {reason}")
        st.info(result["advice"])

    st.subheader("🤖 AtmosIQ AI Intelligence")
    st.write(
        "Generate an AI-powered explanation using the selected location's "
        "current weather and five-day forecast."
    )

    if not GEMINI_API_KEY:
        st.warning("Gemini API key missing. Add GEMINI_API_KEY to your .env file.")
    else:
        if st.button(
            "✨ Generate AI Weather Report",
            type="primary",
            use_container_width=True,
        ):
            try:
                with st.spinner("Gemini is analyzing your weather data..."):
                    st.session_state.ai_report = generate_ai_report(weather, forecast)
            except Exception as error:
                st.error("Gemini API request failed.")
                st.code(f"{type(error).__name__}: {error}")

    if st.session_state.ai_report:
        st.markdown('<div class="ai-panel">', unsafe_allow_html=True)
        st.markdown("### 🌤️ AI Weather Intelligence Report")
        st.markdown(st.session_state.ai_report)
        st.markdown("</div>", unsafe_allow_html=True)

    # =================================================
    # WEATHEROS AI AGENT
    # =================================================

    st.divider()
    st.subheader("🧠 AtmosIQ AI Agent")
    st.write(
        "The Python decision engine checks configured weather thresholds. "
        "Gemini then explains the results and recommendations."
    )

    if st.button(
        "🤖 Run AtmosIQ AI Agent",
        type="primary",
        use_container_width=True,
        key="run_weatheros_agent",
    ):
        try:
            with st.spinner("AtmosIQ is analyzing conditions and preparing recommendations..."):
                agent_analysis = analyze_weather_with_agent(weather, forecast)
                st.session_state.agent_report = generate_agent_explanation(
                    weather, forecast, agent_analysis
                )
                st.session_state.agent_analysis = agent_analysis
        except Exception as error:
            st.error("The AtmosIQ agent could not complete its analysis.")
            st.code(f"{type(error).__name__}: {error}")

    if st.session_state.get("agent_analysis"):
        st.markdown("#### Decision Engine Results")
        for alert in st.session_state.agent_analysis["alerts"]:
            st.warning(alert)
        st.markdown("#### Recommendations")
        for recommendation in st.session_state.agent_analysis["recommendations"]:
            st.write(f"• {recommendation}")

    if st.session_state.get("agent_report"):
        st.markdown('<div class="ai-panel">', unsafe_allow_html=True)
        st.markdown("#### Gemini Agent Explanation")
        st.markdown(st.session_state.agent_report)
        st.markdown("</div>", unsafe_allow_html=True)

    # =================================================
    # 15. WEATHEROS AI CHATBOT
    # =================================================

    st.divider()
    st.subheader("💬 Ask AtmosIQ")
    st.write(
        f"Ask questions about the current weather and forecast for "
        f"**{weather.get('location_label', weather['city'])}**."
    )

    if not GEMINI_API_KEY:
        st.warning("Add GEMINI_API_KEY to your .env file to use the chatbot.")
    else:
        clear_col, info_col = st.columns([1, 3])

        with clear_col:
            if st.button("🗑️ Clear chat", key="clear_weather_chat"):
                st.session_state.chat_history = []
                st.rerun()

        with info_col:
            st.caption(
                "AtmosIQ answers using the weather data currently loaded above."
            )

        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        user_question = st.chat_input(
            "Ask about temperature, rain, humidity, or the forecast...",
            key="weatheros_chat_input",
        )

        if user_question:
            st.session_state.chat_history.append(
                {"role": "user", "content": user_question}
            )

            with st.chat_message("user"):
                st.markdown(user_question)

            with st.chat_message("assistant"):
                with st.spinner("AtmosIQ is checking your weather data..."):
                    try:
                        answer = answer_weather_question(
                            user_question,
                            weather,
                            forecast,
                            st.session_state.chat_history[:-1],
                        )
                        st.markdown(answer)
                        st.session_state.chat_history.append(
                            {"role": "assistant", "content": answer}
                        )
                    except Exception as error:
                        st.error("The chatbot could not generate a response.")
                        st.code(f"{type(error).__name__}: {error}")


# =====================================================
# 16. FOOTER
# =====================================================

st.divider()
st.markdown(
    """
    <div class="footer">
        AtmosIQ | India-Wide AI-Powered Weather Intelligence
        <br>
        Built with Python • Streamlit • OpenWeather • Plotly • Google Gemini
    </div>
    """,
    unsafe_allow_html=True,
)
