import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

ENV_FILE = Path(__file__).with_name(".env")
MODEL_NAME = "openai/gpt-oss-120b"


def get_llm():
    load_dotenv(ENV_FILE, override=True, encoding="utf-8-sig")
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(f"GROQ_API_KEY not found in {ENV_FILE}")

    return ChatOpenAI(
        model=MODEL_NAME,
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )


def get_text(message):
    """Return plain text from a model message or message chunk."""
    content = message.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return "".join(
            item["text"]
            for item in content
            if isinstance(item, dict) and "text" in item
        )

    return str(content)