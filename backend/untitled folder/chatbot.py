import openai

import os
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_response(message):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": message}]
    )
    return response["choices"][0]["message"]["content"]