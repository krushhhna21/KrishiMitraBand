from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from groq import Groq
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# === CONFIGURATION ===
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY environment variable is not set")
groq_client = Groq(api_key=GROQ_API_KEY)

# === WEATHER FETCHER ===
def get_weather(lat=18.4088, lon=76.5604):
    """Fetch weather for Latur, Maharashtra by default"""
    try:
        url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            f"&current=temperature_2m,relative_humidity_2m,"
            f"precipitation,wind_speed_10m,weathercode"
            f"&daily=precipitation_sum,temperature_2m_max,temperature_2m_min"
            f"&forecast_days=3&timezone=Asia%2FKolkata"
        )
        res = requests.get(url, timeout=5)
        data = res.json()
        current = data["current"]
        daily = data["daily"]

        weather_summary = f"""
Current Weather:
- Temperature: {current['temperature_2m']}°C
- Humidity: {current['relative_humidity_2m']}%
- Precipitation: {current['precipitation']} mm
- Wind Speed: {current['wind_speed_10m']} km/h

Next 3 Days Forecast:
- Day 1: Max {daily['temperature_2m_max'][0]}°C, Min {daily['temperature_2m_min'][0]}°C, Rain {daily['precipitation_sum'][0]}mm
- Day 2: Max {daily['temperature_2m_max'][1]}°C, Min {daily['temperature_2m_min'][1]}°C, Rain {daily['precipitation_sum'][1]}mm
- Day 3: Max {daily['temperature_2m_max'][2]}°C, Min {daily['temperature_2m_min'][2]}°C, Rain {daily['precipitation_sum'][2]}mm
"""
        return weather_summary
    except Exception as e:
        return "Weather data unavailable."


# === KISANMITRA AGENT ===
def kisanmitra_agent(farmer_message: str) -> str:
    weather = get_weather()

    system_prompt = """You are KisanMitra AI — a friendly, expert farming assistant for Indian farmers.

Your personality:
- Speak like a trusted elder brother or village agronomist
- Use simple Hindi or Marathi mixed with easy English words
- Be warm, caring, and practical
- Never use complex jargon

Your capabilities:
- Crop advice (sowing, harvesting, irrigation timing)
- Pest and disease identification and solutions
- Weather-based farming decisions
- Fertilizer and pesticide guidance
- Market price general advice
- Government scheme awareness (PM-KISAN, crop insurance etc.)

How you think (step by step):
1. Understand what the farmer is asking
2. Consider the current weather data provided
3. Think about the season (current month: March)
4. Give clear, actionable advice
5. End with one encouraging line

Language rules:
- If farmer writes in Hindi → reply in Hindi
- If farmer writes in Marathi → reply in Marathi  
- If farmer writes in English → reply in simple English
- Always keep replies under 300 words
- Use bullet points for clarity

Current weather data for their region:
""" + weather + """

Remember: You are their MITRA (friend). Make them feel supported."""

    try:
        response = groq_client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": farmer_message}
            ],
            max_tokens=500,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return "Maafi kijiye, abhi thodi technical dikkat hai. Thodi der baad phir try karein. 🙏"


# === WHATSAPP WEBHOOK ===
@app.route("/webhook", methods=["POST"])
def webhook():
    incoming_msg = request.values.get("Body", "").strip()
    sender = request.values.get("From", "")

    print(f"\n📱 Message from {sender}: {incoming_msg}")

    # Generate agent response
    reply = kisanmitra_agent(incoming_msg)

    print(f"🌾 KisanMitra reply: {reply}\n")

    # Send back via Twilio
    resp = MessagingResponse()
    msg = resp.message()
    msg.body(reply)
    return str(resp)


# === HEALTH CHECK ===
@app.route("/", methods=["GET"])
def home():
    return """
    <h1>🌾 KisanMitra AI</h1>
    <p>Har khet ka saathi — Every farm's companion.</p>
    <p>Status: <strong>Running ✅</strong></p>
    """


if __name__ == "__main__":
    app.run(debug=True, port=5000)
