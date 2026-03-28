# 🚁 CrisisPilot OS

> An advanced, AI-powered emergency command center dashboard built to parse chaotic natural language into strictly structured tactical decisions.

**CrisisPilot OS** uses Google's latest **Gemini 2.5 Flash** models to bridge the gap between messy real-world inputs (SOS messages, radio transcripts, civilian text signals) and actionable intelligence.

## ✨ Core Features
- **Intelligence-Grade Structuring:** Instantly converts noisy incoming alerts into a highly-reliable tactical JSON payload including Event Classification, Threat Level, and AI Confidence Vectors.
- **Smart OS Triggers:** Analyzes text streams to automatically extract and inject actionable native workflows directly into the UI:
  - `[TRIGGER:SMS]` natively formats SOS SMS payloads and dispatches them directly via your local device.
  - `[TRIGGER:CALL]` provides 1-click Auto-Dial to `911` / Emergency Services.
  - `[TRIGGER:WEATHER]` queries the browser's native Geolocation API, pulls live environmental data (Temperature & Wind Vectors) from the Open-Meteo API, and generates a live Google Maps coordinate pin for evacuation routing.
- **Next-Gen Command UI:** Premium dark-mode glassmorphism interface featuring asynchronous radar spinners, dynamically rendered threat badges, and custom data metric tracking.

## 🛠 Tech Stack
- **Backend:** Python 3.10, FastAPI, Uvicorn
- **AI Engine:** Google Generative AI (`gemini-2.5-flash`)
- **Frontend:** Pure HTML5, Vanilla JavaScript, CSS3
- **Containerization:** Docker
- **APIs:** Open-Meteo (Live Weather), Browser Geolocation

## 🚀 Quick Setup (Local)

### 1. Requirements
Ensure you have Python 3.10+ installed.

### 2. Install Dependencies
Navigate to the root directory and install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Environment Setup
Create a `.env` file in the root directory and add your active API Key:
```env
GEMINI_API_KEY=your_google_ai_studio_api_key_here
```

### 4. Run the Tactical Dashboard
```bash
uvicorn app:app --host 127.0.0.1 --port 3000 --reload
```
Navigate to `http://127.0.0.1:3000` in your browser to begin analyzing scenarios.

## ☁️ Cloud Deployment (Google Cloud Run)
CrisisPilot OS is Docker-ready and fully optimized for scale. To deploy to the cloud in one command, simply use the Google Cloud SDK CLI:

```bash
gcloud run deploy crisispilot-os \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars="GEMINI_API_KEY=your_key" \
  --port 8080
```
