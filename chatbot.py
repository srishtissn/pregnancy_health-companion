# chatbot.py

import google.generativeai as genai

# Configure with your Gemini API key
genai.configure(api_key="AIzaSyBanECnEk_hshxqIYHGO4K_wdD1OY-J3jw")

# Load Gemini model
model = genai.GenerativeModel("gemini-flash-latest")

def chatbot_response(message):
    """
    Returns response from Gemini AI model
    """
    try:
        response = model.generate_content(message)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
