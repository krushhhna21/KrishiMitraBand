# 🌾 KisanMitra AI — Setup Guide
**Har khet ka saathi. Every farm's companion.**

---

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 2: Get Your Free API Keys

### A) Groq API Key (Free)
1. Go to → https://console.groq.com
2. Sign up (free)
3. Click "API Keys" → Create new key
4. Copy the key

### B) Twilio WhatsApp Sandbox (Free)
1. Go to → https://www.twilio.com/try-twilio
2. Sign up (free trial gives $15 credits)
3. Go to **Messaging → Try it out → Send a WhatsApp message**
4. You'll get a sandbox number like: `+1 415 523 8886`
5. Save your:
   - `TWILIO_ACCOUNT_SID`
   - `TWILIO_AUTH_TOKEN`

---

## Step 3: Set Environment Variables

```bash
# On Windows
set GROQ_API_KEY=your_groq_key_here

# On Mac/Linux
export GROQ_API_KEY=your_groq_key_here
```

---

## Step 4: Run the App

```bash
python app.py
```

You'll see:
```
* Running on http://127.0.0.1:5000
```

---

## Step 5: Expose to Internet (for Twilio webhook)

Download ngrok (free): https://ngrok.com/download

```bash
ngrok http 5000
```

You'll get a URL like:
```
https://abc123.ngrok.io
```

---

## Step 6: Connect Twilio to Your App

1. Go to Twilio Console → WhatsApp Sandbox Settings
2. Set **"When a message comes in"** to:
   ```
   https://abc123.ngrok.io/webhook
   ```
3. Save

---

## Step 7: Test on WhatsApp

1. Send the join code to the Twilio sandbox number
   (Something like: `join <your-sandbox-word>`)
2. Now send any farming question!

### Test Messages to Try:
```
मेरी गेहूं की फसल में पीले पत्ते आ रहे हैं, क्या करूं?
```
```
आज पानी देना चाहिए क्या?
```
```
माझ्या टोमॅटोवर कीड आली आहे
```
```
What fertilizer should I use for onion crop?
```

---

## Project Structure

```
kisanmitra/
├── app.py              # Main Flask app + AI agent
├── requirements.txt    # Dependencies
└── SETUP.md           # This file
```

---

## How the AI Agent Works

```
Farmer sends WhatsApp message
         ↓
Flask receives via Twilio webhook
         ↓
Fetches live weather from Open-Meteo API (FREE)
         ↓
Groq LLaMA3-70B reasons step by step:
  1. What is farmer asking?
  2. What does weather say?
  3. What's the season?
  4. Best advice?
         ↓
Replies in farmer's language (Hindi/Marathi/English)
         ↓
Farmer gets WhatsApp reply in seconds
```

---

## For Hackathon Demo

**Live demo tip:** Have judges WhatsApp the bot directly.
Show them:
1. A Hindi message → Hindi reply with weather context
2. A Marathi message → Marathi reply
3. A pest problem → Step-by-step solution

**Impact statement:**
> "150 million Indian farmers. Most have no agronomist. KisanMitra gives every farmer a free expert in their pocket — in their own language."

---

*Built for hackathon by Krushna Chalwad | KisanMitra AI 🌾*
