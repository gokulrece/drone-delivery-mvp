"""
LLM service that consumes MasumiClient for inference.
Provides a simple prompt_for_route method that asks Masumi to generate a movement plan.
"""

from typing import Dict, Any
from .masumi_client import MasumiClient, MasumiClientError
from ..config.settings import settings
import logging

logger = logging.getLogger("llm_service")

# init client with settings (module-level, for simple PoC)
masumi_client = MasumiClient(
    base_url=str(settings.masumi_base_url),
    auth_url=settings.masumi_auth_url,
    api_key=settings.masumi_api_key
)

def prompt_for_route(pickup: Dict[str, float], destination: Dict[str, float], metadata: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Ask Masumi for a step-by-step plan (simple natural language + suggested ETA).
    For a real integration, use a structured output / schema validation.
    """
    prompt = (
        f"Plan a safe, efficient drone flight from pickup ({pickup['lat']}, {pickup['lon']}) "
        f"to destination ({destination['lat']}, {destination['lon']}). "
        f"Consider battery usage and return-to-base if needed. Provide steps and an ETA estimate in minutes."
    )
    if metadata:
        prompt += f" Additional metadata: {metadata}"

    try:
        resp = masumi_client.infer(model="masumi-flight-planner-1", prompt=prompt)
        logger.info("received plan from masumi")
        # expect resp to contain something like {"plan": "...", "eta_minutes": 12, "steps": [...]}
        return resp
    except MasumiClientError as e:
        logger.exception("LLM inference failed")
        raise
