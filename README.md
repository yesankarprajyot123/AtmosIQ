# AtmosIQ — AI-Powered Weather Intelligence

AtmosIQ is a weather analytics application built with Python and Streamlit. It combines live weather data, forecast visualizations, rule-based weather analysis, and Google Gemini explanations in one dashboard.

## Features

- **India-wide location search** using OpenWeather geocoding.
- **Current weather** including temperature, feels-like temperature, humidity, wind speed, pressure, visibility, and conditions.
- **Five-day forecast** with daily temperature, humidity, and rain-probability summaries.
- **Weather analytics** with interactive Plotly charts.
- **Multi-city comparison** for up to four Indian locations.
- **Weather risk alerts** based on configurable project thresholds.
- **Activity suitability suggestions** for cycling, walking, and outdoor trips.
- **Gemini AI weather report and chatbot** for explanations of supplied weather data.

> Weather alerts and activity scores are informational project heuristics, not official meteorological warnings or guarantees of safety. Daily rain probability is the maximum probability among the available three-hour forecast intervals; it is not a full-day probability.

## Technology Stack

- Python
- Streamlit
- OpenWeather API (current weather, forecast, and geocoding)
- Pandas
- Plotly
- Google Gemini API (`google-genai`)
- python-dotenv

## Project Structure

```text
AtmosIQ/
├── app.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

The `.env` file contains local secrets and must not be committed to Git.

## Setup and Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/yesankarprajyot123/AtmosIQ.git
cd AtmosIQ
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root:

```env
OPENWEATHER_API_KEY=your_openweather_api_key
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model
```

Use API keys from the respective providers. Never publish real keys in source code, screenshots, or GitHub.

### 5. Start the application

```bash
streamlit run app.py
```

## Configuration

AtmosIQ requires:
- An OpenWeather API key for location search, current weather, and forecasts.
- A Google Gemini API key and a model available to that key for AI-generated reports and chat.

Provider access, quotas, and model availability may vary. The application may still display weather data when Gemini features are unavailable, depending on the feature being used.

## Data and Limitations

- Weather data is retrieved from OpenWeather when requested.
- Forecast availability and location coverage depend on the provider.
- The daily forecast summarizes available three-hour forecast entries.
- Rain probability is the maximum `pop` value among the available three-hour intervals for each date.
- Activity scores and alert thresholds are configurable application rules, not validated medical, safety, or official weather-warning systems.
- The current application does not claim to provide a complete historical weather archive.

## Security

- Keep `.env` out of version control.
- Do not hard-code API keys.
- If a key is accidentally committed or exposed, revoke/rotate it with the provider.
- Add new secret names to `.gitignore` before committing.

## Future Improvements

- Automated tests for weather processing and decision rules.
- More robust API retry, timeout, and error handling.
- Optional persistent historical weather storage.
- Improved accessibility and mobile layout.
- Deployment and live application monitoring.

## Author

**Prajyot Raju Yesankar**

GitHub: [@yesankarprajyot123](https://github.com/yesankarprajyot123)

---

*AtmosIQ — Understand weather. Make informed decisions.*
