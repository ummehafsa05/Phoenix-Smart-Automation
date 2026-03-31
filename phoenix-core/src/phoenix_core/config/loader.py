"""Configuration loader utilities."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import toml

from phoenix_core.config.schema import CoreConfig
from phoenix_core.utils.logger import get_logger

logger = get_logger(__name__)


def load_config(path: Optional[str] = None) -> CoreConfig:
    """Load configuration from a TOML file."""
    if path is None:
        return CoreConfig()

    config_path = Path(path)
    if not config_path.exists():
        logger.warning("Config file not found at %s, using defaults.", config_path)
        return CoreConfig(config_path=str(config_path))

    data = toml.loads(config_path.read_text(encoding="utf-8"))
    return CoreConfig(**data, config_path=str(config_path))
