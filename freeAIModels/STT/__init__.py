# This file marks the directory as a Python package.
# Static imports for all STT (Speech-to-Text) provider modules

# Base classes
from engine.STT.base import (
    BaseSTTAudio,
    BaseSTTChat,
    BaseSTTTranscriptions,
    STTCompatibleProvider,
    STTModels,
    TranscriptionResponse,
)

# Provider implementations
from engine.STT.cohere import CohereSTT
from engine.STT.elevenlabs import ElevenLabsSTT

# List of all exported names
__all__ = [
    # Base classes
    "STTCompatibleProvider",
    "BaseSTTTranscriptions",
    "BaseSTTAudio",
    "BaseSTTChat",
    "TranscriptionResponse",
    "STTModels",
    # Providers
    "CohereSTT",
    "ElevenLabsSTT",
]
