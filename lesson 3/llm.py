"""Єдина провайдеро-незалежна обгортка llm() із retry та логуванням токенів.

Підтримує:
- provider="google"    -> Google Gemini (GEMINI_API_KEY)
- provider="openai"    -> OpenAI (OPENAI_API_KEY, опційно: pip install openai)
- provider="anthropic" -> Anthropic Claude (ANTHROPIC_API_KEY, опційно: pip install anthropic)

Запуск демо:
  Windows: .venv\\Scripts\\python.exe llm.py
  macOS:   .venv/bin/python llm.py
"""
import os
import time
from dotenv import load_dotenv

load_dotenv()


def _call_google(prompt: str, system: str, model: str, temperature: float, max_tokens: int) -> dict:
    from google import genai
    from google.genai import types

    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    client = genai.Client(api_key=api_key)
    resp = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system or None,
            temperature=temperature,
            max_output_tokens=max_tokens,
        ),
    )
    usage = resp.usage_metadata
    return {
        "provider": "google",
        "model": model,
        "text": resp.text or "",
        "input_tokens": (usage.prompt_token_count or 0) if usage else 0,
        "output_tokens": (usage.candidates_token_count or 0) if usage else 0,
    }


def _call_openai(prompt: str, system: str, model: str, temperature: float, max_tokens: int) -> dict:
    from openai import OpenAI

    client = OpenAI()  # автоматично бере OPENAI_API_KEY з .env
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    resp = client.chat.completions.create(
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        messages=messages,
    )
    return {
        "provider": "openai",
        "model": model,
        "text": resp.choices[0].message.content or "",
        "input_tokens": resp.usage.prompt_tokens if resp.usage else 0,
        "output_tokens": resp.usage.completion_tokens if resp.usage else 0,
    }


def _call_anthropic(prompt: str, system: str, model: str, temperature: float, max_tokens: int) -> dict:
    import anthropic

    client = anthropic.Anthropic()  # автоматично бере ANTHROPIC_API_KEY з .env
    resp = client.messages.create(
        model=model,
        system=system,          # у Anthropic system — окремий параметр!
        max_tokens=max_tokens,  # у Anthropic max_tokens — обов'язковий!
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}],
    )
    return {
        "provider": "anthropic",
        "model": model,
        "text": resp.content[0].text if resp.content else "",
        "input_tokens": resp.usage.input_tokens if resp.usage else 0,
        "output_tokens": resp.usage.output_tokens if resp.usage else 0,
    }


DEFAULT_MODELS = {
    "google": os.getenv("GEMINI_MODEL", "gemini-4-hydrogen"),
    "openai": "gpt-4.1-mini",
    "anthropic": "claude-sonnet-4-5",
}


def llm(
    prompt: str,
    system: str = "",
    provider: str = "google",
    model: str | None = None,
    temperature: float = 0.0,
    max_tokens: int = 300,
    retries: int = 3,
) -> dict:
    """Уніфікований виклик LLM із retry при 429 / 500 / 503."""
    chosen_model = model or DEFAULT_MODELS[provider]
    dispatch = {
        "google": _call_google,
        "openai": _call_openai,
        "anthropic": _call_anthropic,
    }
    if provider not in dispatch:
        raise ValueError(f"Невідомий провайдер: {provider}. Доступні: {list(dispatch)}")

    for attempt in range(retries):
        try:
            return dispatch[provider](prompt, system, chosen_model, temperature, max_tokens)
        except Exception as err:
            msg = str(err)
            transient = any(code in msg for code in ("429", "500", "502", "503", "529", "timeout", "RESOURCE_EXHAUSTED"))
            if transient and attempt < retries - 1:
                wait = 2 ** attempt  # 1, 2, 4 секунди
                print(f"[retry {attempt + 1}/{retries - 1}] Тимчасова помилка ({msg[:80]}). Чекаємо {wait} с...")
                time.sleep(wait)
                continue
            raise


if __name__ == "__main__":
    res = llm(
        prompt="<data>Доставка зайняла 5 днів, але товар чудовий.</data>",
        system="Визнач тональність відгуку (позитивний / нейтральний / негативний) одним словом.",
        provider="google",
    )
    print(res)
