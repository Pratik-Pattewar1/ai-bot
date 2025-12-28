import os
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import google.generativeai as genai

app = Flask(_name_)

# 1. SETUP GEMINI AI
# It will get the API key from Render's settings for safety
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

# These are the instructions for the AI
hospital_instructions = """
You are a professional Hospital Receptionist. 
Your job is to help patients book appointments.
1. Be polite and professional.
2. Ask for the patient's Full Name.
3. Ask which department they need (Cardiology, Pediatrics, General, etc.).
4. Ask for their preferred Date and Time.
Keep your answers short enough for WhatsApp.
"""

model = genai.GenerativeModel(
    model_name='gemini-1.5-flash',
    system_instruction=hospital_instructions
)

# 2. THE WEBHOOK (The link between Twilio and this code)
@app.route("/webhook", methods=['POST'])
def whatsapp_bot():
    # Get the message from the user
    user_msg = request.values.get('Body', '')

    # Send that message to Gemini
    ai_response = model.generate_content(user_msg)
    
    # Send the AI's response back to Twilio
    twilio_resp = MessagingResponse()
    twilio_resp.message(ai_response.text)
    
    return str(twilio_resp)

if _name_ == "_main_":
    app.run(host='0.0.0.0', port=5000)