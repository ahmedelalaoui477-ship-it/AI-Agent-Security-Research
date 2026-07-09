"""
config.py

Purpose:
    Load application configuration from the .env file and expose it
    through a single immutable Config object.

Security Responsibility:
    - Never hardcode secrets.
    - Provide a single source of truth for configuration.
    - Prevent runtime modification of configuration values.
"""

from dataclasses import dataclass
import os

from dotenv import load_dotenv

# Load variables from .env into the process environment
load_dotenv()


@dataclass(frozen=True)
class Config:
    """
    Immutable application configuration.

    All values are loaded once at application startup.
    """

    # Default LLM configuration
    provider_priority: str
    default_model: str

    # API Keys
    groq_api_key: str
    gemini_api_key: str
    openrouter_api_key: str


config = Config(
    provider_priority=os.getenv(
    "PROVIDER_PRIORITY",
    "gemini,groq,openrouter",
),
    default_model=os.getenv("DEFAULT_MODEL", "gemini-2.5-flash"),

    groq_api_key=os.getenv("GROQ_API_KEY", ""),
    gemini_api_key=os.getenv("GEMINI_API_KEY", ""),
    openrouter_api_key=os.getenv("OPENROUTER_API_KEY", ""),
)
