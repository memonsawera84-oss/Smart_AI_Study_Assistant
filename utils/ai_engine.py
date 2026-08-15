import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

print("API KEY:", api_key)

client = Groq(api_key=api_key)


def ask_ai(prompt, language="English"):
    system_prompt = f"""
You are Smart AI Study Assistant.

Answer in {language}.

Explain everything simply for students.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            temperature=0.5,
            max_tokens=1024,
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {e}"