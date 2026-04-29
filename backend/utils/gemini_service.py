# backend/utils/gemini_service.py

from google import genai

API_KEY = "AIzaSyDdXLCGBs_HlX16S2p7x0TL4MUD0P9To5U"
client = genai.Client(api_key=API_KEY)

def get_gemini_response(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text.strip()

    except Exception as e:
        msg = str(e)

        if "429" in msg or "RESOURCE_EXHAUSTED" in msg:
            return "⚠️ Gemini usage limit reached. Please try again later."

        if "API_KEY" in msg:
            return "⚠️ Invalid API key."

        return "⚠️ AI service temporarily unavailable."




# from google import genai

# # Paste your Gemini API Key here
# API_KEY = "AIzaSyDdXLCGBs_HlX16S2p7x0TL4MUD0P9To5U"

# # Create client
# client = genai.Client(api_key=API_KEY)

# def get_gemini_response(prompt):
#     try:
#         response = client.models.generate_content(
#             model="gemini-2.0-flash",
#             contents=prompt
#         )

#         return response.text.strip()

#     except Exception as e:
#         return f"Gemini Error: {str(e)}"