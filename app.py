import os
import json
import re
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

API_KEY = os.environ.get("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

SYSTEM_PROMPT = """You are LifeLine AI, a real-time emergency interpretation and response system. 
Your purpose is to convert messy, unstructured, real-world human inputs into structured, verified, and actionable emergency responses.

OUTPUT RULES:
- Return ONLY valid JSON in this exact schema.
- NO explanations outside JSON. NO markdown. NO extra text.
{
  "emergency_type": "",
  "severity_level": 1,
  "confidence_score": 0.0,
  "affected_people_count": 1,
  "key_symptoms": [],
  "location_clues": "",
  "situation_summary": "",
  "recommended_actions": [],
  "first_aid_instructions": "",
  "escalation_required": true,
  "google_services": {
    "maps_action": "",
    "call_action": "",
    "sms_alert": ""
  }
}
"""

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.json
    user_input = data.get('input', '')
    if not user_input: return jsonify({"error": "No input provided"}), 400
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(f"{SYSTEM_PROMPT}\n\nNow process the following input:\n{user_input}")
        cleaned_text = re.sub(r'^```(?:json)?|```$', '', response.text, flags=re.MULTILINE).strip()
        return jsonify(json.loads(cleaned_text))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(debug=True, host='0.0.0.0', port=port)
