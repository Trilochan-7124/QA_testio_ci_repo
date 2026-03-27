from __future__ import annotations

from functools import lru_cache
import os
from pathlib import Path
from typing import Any

import yaml


ROOT_DIR = Path(__file__).resolve().parents[2]
CONFIG_FILE = ROOT_DIR / "config" / "settings.yaml"


@lru_cache(maxsize=1)
def load_settings() -> dict[str, Any]:
    with CONFIG_FILE.open("r", encoding="utf-8") as stream:
        raw_config = yaml.safe_load(stream)

    selected_env = os.getenv("TEST_ENV", raw_config["environment"])
    env_config = raw_config[selected_env]
    merged = {"environment": selected_env, **env_config}

    if os.getenv("BASE_URL"):
        merged["base_url"] = os.getenv("BASE_URL")
    if os.getenv("API_BASE_URL"):
        merged["api_base_url"] = os.getenv("API_BASE_URL")
    if os.getenv("API_TOKEN"):
        merged["api_token"] = os.getenv("API_TOKEN")
    if os.getenv("BROWSER"):
        merged["browser"] = os.getenv("BROWSER")
    if os.getenv("HEADLESS"):
        merged["headless"] = os.getenv("HEADLESS", "true").strip().lower() in {"1", "true", "yes", "on"}

    return merged
