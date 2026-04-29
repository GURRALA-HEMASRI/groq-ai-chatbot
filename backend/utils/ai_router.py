# backend/utils/ai_router.py
# FIXED GROQ ONLY BACKEND

import requests

GROQ_KEY = "YOUR_GROQ_API_KEY""

def get_ai_reply(prompt):
    try:
        url = "https://api.groq.com/openai/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {GROQ_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {
                    "role": "system",
                    "content": "You are a smart helpful AI assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.7
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=30
        )

        data = response.json()

        if response.status_code == 200:
            return data["choices"][0]["message"]["content"]

        return f"Groq Error: {data}"

    except Exception as e:
        return f"Server Error: {str(e)}"