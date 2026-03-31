"""SDK client for Phoenix services."""

from __future__ import annotations

from typing import Dict

import httpx

from phoenix_core.utils.logger import get_logger

logger = get_logger(__name__)


class PhoenixClient:
    """Minimal SDK client for Phoenix services."""

    def __init__(self, base_url: str = "http://localhost:8000") -> None:
        self.base_url = base_url
        self._client = httpx.Client(base_url=base_url)

    def generate_tests(self) -> Dict[str, str]:
        """Placeholder for generating tests."""
        logger.info("Generating tests (base_url=%s).", self.base_url)
        return {"status": "ok", "action": "generate_tests"}

    def execute_tests(self) -> Dict[str, str]:
        """Placeholder for executing tests."""
        logger.info("Executing tests (base_url=%s).", self.base_url)
        return {"status": "ok", "action": "execute_tests"}
