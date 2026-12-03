# 🌦️ AtmosIQ — AI-Powered Weather Intelligence Platform

\<p align="center">   \*\*Turning Weather Data into Intelligent Insights with Python, Data Analytics and Generative AI\*\* \</p>

\<p align="center">   \<a href="[https://yesankarprajyot123-atmosiq-app-hxuniq.streamlit.app/](https://yesankarprajyot123-atmosiq-app-hxuniq.streamlit.app/)">🚀 Live Application\</a> •   \<a href="[https://github.com/yesankarprajyot123/AtmosIQ](https://github.com/yesankarprajyot123/AtmosIQ)">💻 GitHub Repository\</a> \</p>

---

## 📌 1. Project Overview

**AtmosIQ** is an AI-powered weather intelligence platform that combines real-time weather data, interactive analytics, Python-based decision logic, and Google Gemini AI to deliver useful weather insights and recommendations.

The platform helps users explore weather conditions across Indian cities, compare locations, understand forecasts, and make informed decisions about outdoor activities.

Unlike a basic weather application, AtmosIQ combines data analytics, artificial intelligence, and decision-making logic in one interactive platform.

### 🎯 Project Objectives

- Provide real-time weather information for Indian cities.
- Analyze weather conditions using Python.
- Present weather trends through interactive visualizations.
- Generate AI-powered weather explanations.
- Compare weather conditions across multiple locations.
- Provide weather-based activity recommendations.
- Identify potentially risky weather conditions using configurable rules.

### 🌐 Live Application

[**Open AtmosIQ — Live Demo**](https://yesankarprajyot123-atmosiq-app-hxuniq.streamlit.app/)

---

## 📸 2. Application Screenshots

### 1. Main Dashboard

![AtmosIQ Dashboard](screenshots/dashboard.png)

Main dashboard displaying weather information and application features.

### 2. Five-Day Weather Forecast

![AtmosIQ Forecast](screenshots/forecast.png)

Weather forecast information with interactive weather analytics.

### 3. Gemini AI Weather Report

![AtmosIQ AI Report](screenshots/ai-report.png)

AI-generated weather explanations powered by Google Gemini.

## ✨ 3. Key Features

### 3.1 India-Wide City Search

- Search for Indian cities.
- Retrieve location coordinates using geocoding.
- Display weather information for selected locations.

### 3.2 Real-Time Weather Monitoring

View available weather information, including:

- Temperature
- Feels-like temperature
- Humidity
- Wind speed
- Atmospheric pressure
- Weather conditions

### 3.3 Five-Day Weather Forecast

Explore upcoming weather conditions through forecast information and interactive visualizations.

### 3.4 Interactive Data Analytics

Use Pandas and Plotly to analyze and visualize:

- Temperature trends
- Humidity levels
- Rain probability
- Forecast comparisons

### 3.5 Gemini AI Weather Reports

Generate natural-language explanations of weather conditions using Google Gemini.

### 3.6 AI Weather Chatbot

Ask weather-related questions and receive AI-generated responses.

### 3.7 Smart Activity Recommendations

Get weather-based suggestions for:

- Walking
- Cycling
- Outdoor trips

### 3.8 Multi-City Weather Comparison

Compare current weather conditions across up to four selected cities.

### 3.9 Weather Alerts and Risk Monitoring

A Python-based decision engine evaluates available weather conditions against configurable thresholds to identify potential risks.

---

## 🏗️ 4. System Architecture

AtmosIQ connects the user interface, external APIs, data processing, and AI services.

```text
                  USER
                    |
                    v
          STREAMLIT INTERFACE
                    |
                    v
           PYTHON APPLICATION
                    |
          +---------+---------+
          |                   |
          v                   v
    OPENWEATHER API       GOOGLE GEMINI
          |                   |
          v                   v
     WEATHER DATA          AI INSIGHTS
          |                   |
          v                   |
     DATA PROCESSING           |
          |                   |
          v                   |
    WEATHER ANALYSIS           |
          |                   |
          +---------+---------+
                    |
                    v
          WEATHER DECISION ENGINE
                    |
                    v
             FINAL OUTPUT
                    |
       +------------+------------+
       |            |            |
       v            v            v
    FORECASTS     ALERTS     RECOMMENDATIONS
                    |
                    v
           INTERACTIVE ANALYTICS
```

### Application Workflow

1. User searches for a city.
2. The application retrieves location coordinates.
3. OpenWeather provides current weather and forecast information.
4. Python processes the retrieved information.
5. Plotly presents interactive analytics.
6. Gemini AI generates weather explanations and chatbot responses.
7. The decision engine evaluates weather conditions.
8. AtmosIQ displays forecasts, alerts, and recommendations.

---

## 🛠️ 5. Technology Stack

| Category               | Technology                |
| ---------------------- | ------------------------- |
| Programming Language   | Python                    |
| Frontend Framework     | Streamlit                 |
| Weather API            | OpenWeather API           |
| Generative AI          | Google Gemini             |
| Data Processing        | Pandas                    |
| Data Visualization     | Plotly                    |
| Environment Management | Python Dotenv             |
| Version Control        | Git                       |
| Source Code Hosting    | GitHub                    |
| Deployment             | Streamlit Community Cloud |

### Why These Technologies?

- **Python:** Application development, data processing, and decision logic.
- **Streamlit:** Interactive web application development.
- **OpenWeather API:** Weather information and forecast data.
- **Google Gemini:** AI-generated explanations and chatbot responses.
- **Pandas:** Data handling and analysis.
- **Plotly:** Interactive data visualizations.

---

## 📂 6. Project Folder Structure

```text
AtmosIQ/
│
├── app.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
│
└── screenshots/
    ├── dashboard.png
    ├── forecast.png
    └── ai-report.png
```

**Note:** The `.env` file is used locally and must never be committed to GitHub. The screenshot files must be uploaded separately.

---

## ⚙️ 7. Installation and Setup

Follow these steps to run AtmosIQ locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/yesankarprajyot123/AtmosIQ.git
```

### Step 2: Navigate to the Project Folder

```bash
cd AtmosIQ
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure API Credentials

Create a `.env` file in the project root.

Add your own API credentials:

```env
OPENWEATHER_API_KEY=your_openweather_api_key
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model
```

Get your API credentials:

- [OpenWeather API](https://openweathermap.org/api)
- [Google AI Studio](https://aistudio.google.com/)

**Security:** Never publish actual API keys or upload your `.env` file to GitHub.

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📊 8. Weather Data and Intelligence

AtmosIQ retrieves weather information from external services and processes it through Python.

### Data Processing

The application works with available weather information such as:

- Temperature
- Humidity
- Wind speed
- Rain probability
- Weather conditions
- Forecast timestamps

### Weather Intelligence

The decision engine supports:

- Activity recommendations
- Weather risk identification
- Weather condition interpretation

### Important Limitations

- Activity recommendations and risk thresholds are illustrative project heuristics, not official meteorological warnings or safety guarantees.
- Daily rain probability is calculated using the maximum available 3-hour forecast probability for that date, rather than a complete daily probability calculation.
- The application does not currently maintain a complete historical weather archive.
- Weather availability and forecast coverage depend on the external API provider.

---

## 🤖 9. Artificial Intelligence Integration

AtmosIQ integrates Google Gemini to provide natural-language weather intelligence.

### AI Weather Reports

Explains available weather conditions in understandable language.

### AI Weather Chatbot

Allows users to ask questions about available weather information.

### Role of AI

- Natural-language explanations
- Weather-related question answering
- User-friendly interpretation of weather information

AI-generated responses may contain inaccuracies and should not replace official weather alerts or emergency guidance.

---

## 🚀 10. Deployment

AtmosIQ is deployed using Streamlit Community Cloud.

### Live Deployment

**Application URL:**

[https://yesankarprajyot123-atmosiq-app-hxuniq.streamlit.app/](https://yesankarprajyot123-atmosiq-app-hxuniq.streamlit.app/)

### Deployment Configuration

| Setting    | Value                      |
| ---------- | -------------------------- |
| Platform   | Streamlit Community Cloud  |
| Repository | yesankarprajyot123/AtmosIQ |
| Branch     | main                       |
| Main File  | app.py                     |

### API Secret Management

Application credentials are configured through Streamlit Cloud Secrets rather than being stored in the public GitHub repository.

---

## 🔐 11. Security and Best Practices

- API keys are stored in environment variables or deployment secrets.
- `.env` is excluded from Git tracking.
- `.env.example` contains placeholders only.
- Dependencies are maintained in `requirements.txt`.
- Source code is maintained using Git and GitHub.

Never commit private credentials to a public repository.

---

## 🔮 12. Future Enhancements

Potential improvements include:

- Historical weather analytics
- Advanced agricultural weather recommendations
- More detailed weather risk analysis
- Automated weather notifications
- Additional weather data sources
- Improved mobile interface
- Enhanced data visualization
- Advanced AI-powered weather insights

These are proposed improvements and are not necessarily implemented in the current version.

---

## 🎓 13. Learning Outcomes

This project demonstrates practical experience with:

- Python application development
- REST API integration
- Data processing using Pandas
- Interactive visualization using Plotly
- Generative AI integration
- Environment and API key management
- Git and GitHub workflows
- Streamlit application deployment
- Rule-based decision-making systems

---

## 🎯 14. Project Objective and Conclusion

AtmosIQ demonstrates how weather APIs, Python programming, data analytics, and Generative AI can be combined to build an interactive weather intelligence platform.

The project focuses on transforming raw weather information into understandable visual insights and practical recommendations.

It represents a practical application of software development, data analytics, and AI integration.

---

## 👨‍💻 15. Developer

**Prajyot Raju Yesankar**

B.Tech — Computer Science & Design

- **GitHub:** [@yesankarprajyot123](https://github.com/yesankarprajyot123)
- **Project Repository:** [AtmosIQ](https://github.com/yesankarprajyot123/AtmosIQ)
- **Live Application:** [AtmosIQ Live Demo](https://yesankarprajyot123-atmosiq-app-hxuniq.streamlit.app/)

---

\<p align="center">

**Built with Python • Data Analytics • Artificial Intelligence**

⭐ If you find AtmosIQ interesting, consider giving this repository a star!

\</p>
