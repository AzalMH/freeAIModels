"""Authentication-required OpenAI-compatible providers."""

from engine.llm.Auth.cerebras import Cerebras
from engine.llm.Auth.deep_ai import DeepAI
from engine.llm.Auth.groq import Groq
from engine.llm.Auth.huggingface import HuggingFace
from engine.llm.Auth.nvidia import Nvidia
from engine.llm.Auth.openrouter import OpenRouter
from engine.llm.Auth.sambanova import Sambanova
from engine.llm.Auth.textpollinations import TextPollinations
from engine.llm.Auth.together_ai import TogetherAI
from engine.llm.Auth.two_ai import TwoAI
from engine.llm.Auth.upstage import Upstage
from engine.llm.Auth.zenmux import Zenmux
from engine.llm.Auth.uncensoredchat import UncensoredChat

__all__ = [
    "DeepAI",
    "TogetherAI",
    "TwoAI",
    "Cerebras",
    "Groq",
    "HuggingFace",
    "Nvidia",
    "OpenRouter",
    "Sambanova",
    "TextPollinations",
    "Upstage",
    "Zenmux",
    "UncensoredChat"
]
