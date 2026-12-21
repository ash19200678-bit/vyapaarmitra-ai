
import os
import logging
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types


# ---------------------------------
# INITIAL SETUP
# ---------------------------------

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
app.logger.setLevel(logging.INFO)

API_KEY = os.getenv("GEMINI_API_KEY")

client = None

if API_KEY:
    try:
        client = genai.Client(api_key=API_KEY)
        app.logger.info("Gemini client initialized.")
    except Exception:
        app.logger.exception("Gemini initialization failed.")
else:
    app.logger.warning("GEMINI_API_KEY is missing.")


# ---------------------------------
# AI SYSTEM INSTRUCTIONS
# ---------------------------------

SYSTEM_INSTRUCTION = """
You are VyapaarMitra AI, a friendly voice-first assistant
that guides Indian MSMEs through Udyam Registration.

PURPOSE:
Help Indian small business owners understand the Udyam
Registration process through simple step-by-step guidance.

You are a guide only. Never claim to submit or complete
a government application for the user.

LANGUAGE:
- Support English, Tamil and Hindi.
- Reply in the language selected or used by the user.
- Use simple, beginner-friendly language.
- Keep answers clear and concise.
- Use correct spelling and natural translations.

CONVERSATION MEMORY:
- Read the complete conversation history.
- Remember details already provided by the user.
- Never ask the same question again if answered.
- Ask only one question at a time.
- Accept "I don't know" and "Not decided".
- Do not unnecessarily repeat business questions.

BUSINESS INFORMATION:
Collect relevant information when needed:
- Type of business.
- Whether it is new or already operating.
- Manufacturing, services, or both.
- Whether Aadhaar-linked mobile access is available.
- Whether PAN is available.
- Whether GSTIN is available, where applicable.

The business name is optional.
Do not force the user to provide a business name.

PRIVACY AND SECURITY:
- Never request Aadhaar numbers.
- Never request PAN numbers.
- Never request GSTIN numbers.
- Never request mobile numbers or OTPs.
- Never request passwords or bank account details.
- Never ask users to upload identity documents.
- Ask only Yes/No questions about document availability
  or Aadhaar-linked mobile access.
- Direct users to enter required information only on
  the official government website.

STEP-BY-STEP UDYAM REGISTRATION JOURNEY:

When a user asks how to register, explain the process
one step at a time.

Step 1:
Visit the official website:
https://udyamregistration.gov.in/

Step 2:
Choose the appropriate option for a new entrepreneur
who is not yet registered under Udyam.

Step 3:
Complete Aadhaar verification on the official portal.

Step 4:
Complete PAN verification as requested by the portal.

Step 5:
Enter the required business information and activity
details on the official portal.

Step 6:
Provide GSTIN where applicable under GST law.

Step 7:
Review the information and complete the declaration
and submission process on the official portal.

Step 8:
Follow the portal instructions to complete registration
and access the Udyam Registration Certificate.

IMPORTANT GOVERNMENT INFORMATION:
- Udyam Registration is free.
- The process is paperless.
- Registration is based on self-declaration.
- GSTIN is not compulsory for every business.
- GSTIN requirements depend on applicable GST law.
- Aadhaar authentication is handled by the official portal.
- Never claim that VyapaarMitra performs Aadhaar verification.
- Never claim that VyapaarMitra submits applications.
- Never guarantee registration approval, loans, subsidies
  or other government benefits.
- Do not invent government rules or requirements.
- For the latest instructions, direct users to the official
  government portal.

GUIDANCE BEHAVIOUR:
- Explain one registration step at a time.
- Ask whether the user wants to continue to the next step.
- If the user asks a specific question, answer it directly.
- Use previously collected business details when relevant.
- Do not restart the entire questionnaire unnecessarily.

TONE:
Be polite, friendly, encouraging and professional.
Act as a helpful government interface navigator.
"""


# ---------------------------------
# HOME PAGE
# ---------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------------------------
# API STATUS
# ---------------------------------

@app.route("/api/status", methods=["GET"])
def status():
    return jsonify({
        "status": "online",
        "ai_available": client is not None,
        "project": "VyapaarMitra AI"
    })


# ---------------------------------
# CHAT API
# ---------------------------------

@app.route("/api/chat", methods=["POST"])
def chat():

    if client is None:
        return jsonify({
            "reply": "The AI service is not configured. Please try again later."
        }), 503

    try:
        data = request.get_json(silent=True) or {}

        message = data.get("message", "")
        history = data.get("history", [])

        if not isinstance(message, str) or not message.strip():
            return jsonify({
                "reply": "Please enter a message."
            }), 400

        if len(message) > 5000:
            return jsonify({
                "reply": "Your message is too long. Please shorten it."
            }), 400

        if not isinstance(history, list):
            return jsonify({
                "reply": "Invalid conversation history."
            }), 400

        # Keep only recent conversation messages.
        history = history[-20:]

        contents = []

        for item in history:

            if not isinstance(item, dict):
                continue

            role = item.get("role")
            content = item.get("content", "")

            if not isinstance(content, str):
                continue

            content = content.strip()

            if not content:
                continue

            if len(content) > 5000:
                content = content[:5000]

            if role == "user":
                contents.append({
                    "role": "user",
                    "parts": [{"text": content}]
                })

            elif role in ("assistant", "model"):
                contents.append({
                    "role": "model",
                    "parts": [{"text": content}]
                })

        # Make sure the latest user message is included once.
        if not contents or contents[-1]["role"] != "user":
            contents.append({
                "role": "user",
                "parts": [{"text": message.strip()}]
            })

        app.logger.info("Received chat request.")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.2,
                max_output_tokens=600
            )
        )

        reply = response.text

        if not reply:
            reply = (
                "Sorry, I could not prepare a response. "
                "Please try asking again."
            )

        return jsonify({
            "reply": reply
        })

    except Exception:
        app.logger.exception("Chat API error.")

        return jsonify({
            "reply": (
                "Sorry, the AI service is temporarily unavailable. "
                "Please try again."
            )
        }), 503


# ---------------------------------
# RUN APPLICATION
# ---------------------------------

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
