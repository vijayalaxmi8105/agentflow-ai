import time

from groq import Groq, RateLimitError

from app.config import settings

_client = Groq(api_key=settings.groq_api_key)


def ask_llm(
    prompt: str,
    system: str = "You are a helpful assistant.",
    max_words: int = 350,
    max_tokens: int = 2000,
) -> str:
    system = f"{system}\n\nBe concise: keep your answer under {max_words} words."

    for attempt in range(4):
        try:
            response = _client.chat.completions.create(
                model=settings.groq_model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.3,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content or ""
        except RateLimitError:
            if attempt == 3:
                raise
            time.sleep(20 * (attempt + 1))  # wait 20s, 40s, 60s
    return ""