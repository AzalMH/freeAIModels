"""
Provider management and initialization for the freeAIModels API.
"""

import inspect
import sys
from typing import Any, Dict, Optional, Tuple

from litprinter import ic
from starlette.status import HTTP_404_NOT_FOUND, HTTP_500_INTERNAL_SERVER_ERROR

from .config import AppConfig
from .exceptions import APIError

# Cache for provider instances to avoid reinitialization on every request
provider_instances: Dict[str, Any] = {}


def _get_available_models(
    provider_class: Any, attribute_name: str = "AVAILABLE_MODELS"
) -> list[str]:
    """Return a normalized list of model names for a provider class."""
    available = getattr(provider_class, attribute_name, None)

    # Many providers expose AVAILABLE_MODELS as a property on the instance.
    if isinstance(available, property):
        try:
            available = getattr(provider_class(), attribute_name, [])
        except Exception:
            available = []

    if available is None:
        return []

    if isinstance(available, str):
        return [available]

    if isinstance(available, (list, tuple, set)):
        return [model for model in available if isinstance(model, str) and model]

    if hasattr(available, "__iter__"):
        return [model for model in available if isinstance(model, str) and model]

    return []


def initialize_provider_map() -> None:
    """Initialize the provider map by discovering available providers."""
    ic.configureOutput(prefix="INFO| ")
    ic("Initializing provider map...")

    try:
        import importlib

        # Ensure llm is loaded in sys.modules
        importlib.import_module("freeAIModels.llm")
        module = sys.modules["freeAIModels.llm"]
        from freeAIModels.llm.base import OpenAICompatibleProvider, SimpleModelList

        provider_count = 0
        model_count = 0

        for name, obj in inspect.getmembers(module):
            if (
                inspect.isclass(obj)
                and issubclass(obj, OpenAICompatibleProvider)
                and obj.__name__ != "OpenAICompatibleProvider"
            ):
                # Only include providers that don't require authentication
                if hasattr(obj, "required_auth") and not getattr(obj, "required_auth", True):
                    if obj.__name__ in ("AIForg",):
                        continue  # AIForg: 402 credits exhausted
                    provider_name = obj.__name__
                    AppConfig.provider_map[provider_name] = obj
                    provider_count += 1

                    # Register available models for this provider
                    for model in _get_available_models(obj):
                        model_key = f"{provider_name}/{model}"
                        AppConfig.provider_map[model_key] = obj
                        model_count += 1

        if not AppConfig.provider_map:
            ic.configureOutput(prefix="ERROR| ")
            ic("No providers found")
            raise APIError("No providers available", HTTP_500_INTERNAL_SERVER_ERROR)

        ic.configureOutput(prefix="INFO| ")
        ic(f"Initialized {provider_count} providers with {model_count} models")

    except Exception as e:
        ic.configureOutput(prefix="ERROR| ")
        ic(f"Failed to initialize provider map: {e}")
        raise APIError(f"Provider initialization failed: {e}", HTTP_500_INTERNAL_SERVER_ERROR)


def resolve_provider_and_model(model_identifier: str) -> Tuple[Any, str]:
    """Resolve provider class and model name from model identifier."""
    provider_class = None
    model_name = None

    # Check for explicit provider/model syntax
    if model_identifier in AppConfig.provider_map and "/" in model_identifier:
        provider_class = AppConfig.provider_map[model_identifier]
        _, model_name = model_identifier.split("/", 1)
    elif "/" in model_identifier:
        provider_name, model_name = model_identifier.split("/", 1)
        provider_class = AppConfig.provider_map.get(provider_name)
    else:
        provider_class = AppConfig.provider_map.get(AppConfig.default_provider)
        model_name = model_identifier

    if not provider_class:
        available_providers = list(set(v.__name__ for v in AppConfig.provider_map.values()))
        raise APIError(
            f"Provider for model '{model_identifier}' not found. Available providers: {available_providers}",
            HTTP_404_NOT_FOUND,
            "model_not_found",
            param="model",
        )

    # Validate model availability
    if hasattr(provider_class, "AVAILABLE_MODELS") and model_name is not None:
        available = getattr(provider_class, "AVAILABLE_MODELS", None)
        # If it's a property, get from instance
        if isinstance(available, property):
            try:
                available = getattr(provider_class(), "AVAILABLE_MODELS", [])
            except Exception:
                available = []
        # If still not iterable, normalize to an empty list
        if not isinstance(available, (list, tuple, set)):
            available = (
                list(available)
                if available and hasattr(available, "__iter__") and not isinstance(available, str)
                else []
            )
        if available and model_name not in available:
            raise APIError(
                f"Model '{model_name}' not supported by provider '{provider_class.__name__}'. Available models: {available}",
                HTTP_404_NOT_FOUND,
                "model_not_found",
                param="model",
            )

    return provider_class, model_name


def get_provider_instance(provider_class: Any):
    """Return a cached instance of the provider, creating it if necessary."""
    key = provider_class.__name__
    instance = provider_instances.get(key)
    if instance is None:
        try:
            instance = provider_class()
        except TypeError as e:
            # Handle abstract class instantiation error
            if "abstract class" in str(e):
                from .exceptions import APIError

                raise APIError(
                    f"Provider misconfiguration: Cannot instantiate abstract class '{provider_class.__name__}'. Please check the provider implementation.",
                    HTTP_500_INTERNAL_SERVER_ERROR,
                    "provider_error",
                )
            raise
        provider_instances[key] = instance
    return instance
