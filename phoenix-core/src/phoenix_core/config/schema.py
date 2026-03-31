"""Configuration schema for Phoenix core."""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field


class CoreConfig(BaseModel):
    """Core configuration schema."""

    project_name: str = "phoenix-project"
    base_url: str = "http://localhost:8000"
    environment: str = Field(default="local")
    config_path: Optional[str] = None
