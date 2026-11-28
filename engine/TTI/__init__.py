# This file marks the directory as a Python package.
# Static imports for all TTI (Text-to-Image) provider modules

# Base classes
from engine.TTI.base import (
    BaseImages,
    TTICompatibleProvider,
)

# Provider implementations
from engine.TTI.bingimage import BingImageAI
from engine.TTI.lexica import Lexica
from engine.TTI.magichour import MagicHourAI
from engine.TTI.magicstudio import MagicStudioAI
from engine.TTI.miragic import MiragicAI
from engine.TTI.nologintool import NoLoginTool
from engine.TTI.onefreeai import OneFreeAI
from engine.TTI.perchance import PerchanceAI
from engine.TTI.pollinations import PollinationsAI
from engine.TTI.raphael import RaphaelAI
from engine.TTI.stablehorde import StableHordeAI
from engine.TTI.together import TogetherImage

# Utility classes
from engine.TTI.utils import (
    ImageData,
    ImageResponse,
)
from engine.TTI.visualgpt import VisualGPT

# List of all exported names
__all__ = [
    # Base classes
    "TTICompatibleProvider",
    "BaseImages",
    # Utilities
    "ImageData",
    "ImageResponse",
    # Providers
    "BingImageAI",
    "MagicHourAI",
    "MagicStudioAI",
    "NoLoginTool",
    "OneFreeAI",
    "PollinationsAI",
    "RaphaelAI",
    "StableHordeAI",
    "TogetherImage",
    "MiragicAI",
    "Lexica",
    "PerchanceAI",
    "VisualGPT",
]
