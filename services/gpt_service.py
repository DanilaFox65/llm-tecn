import openai
from core.settings import OPENAI_API_KEY

openai.api_key = OPENAI_API_KEY

def generate_text(prompt: str, model="gpt-4", max_tokens=150):
    response = openai.ChatCompletion.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens
    )
    return response.choices[0].message.content
