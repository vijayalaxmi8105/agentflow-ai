from groq import Groq

from app.config import settings

_client = Groq(api_key=settings.groq_api_key)


def ask_llm(prompt: str, system: str = "You are a helpful assistant.") -> str:
    response = _client.chat.completions.create(
        model=settings.groq_model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content