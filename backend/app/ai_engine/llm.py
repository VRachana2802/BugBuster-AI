"""Thin wrapper around the OpenAI API. Returns None when no key is configured
so every caller can fall back to deterministic output."""
from app.core.config import settings
from app.core.logging import logger


def complete(system: str, user: str) -> str | None:
    if not settings.OPENAI_API_KEY:
        return None
    try:
        from openai import OpenAI

        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        resp = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            temperature=0.2,
        )
        return resp.choices[0].message.content
    except Exception as exc:  # network, auth, quota...
        logger.warning("LLM call failed: %s", exc)
        return None


def strip_code_fence(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        return "\n".join(lines).strip()
    return text
