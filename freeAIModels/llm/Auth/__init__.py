"""Authentication-required OpenAI-compatible providers."""

from freeAIModels.llm.Auth.cerebras import Cerebras
from freeAIModels.llm.Auth.deep_ai import DeepAI
from freeAIModels.llm.Auth.groq import Groq
from freeAIModels.llm.Auth.huggingface import HuggingFace
from freeAIModels.llm.Auth.nvidia import Nvidia
from freeAIModels.llm.Auth.openrouter import OpenRouter
from freeAIModels.llm.Auth.sambanova import Sambanova
from freeAIModels.llm.Auth.textpollinations import TextPollinations
from freeAIModels.llm.Auth.together_ai import TogetherAI
from freeAIModels.llm.Auth.two_ai import TwoAI
from freeAIModels.llm.Auth.upstage import Upstage
from freeAIModels.llm.Auth.zenmux import Zenmux
from freeAIModels.llm.Auth.uncensoredchat import UncensoredChat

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
