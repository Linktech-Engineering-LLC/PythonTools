# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-08-10
 Modified: 2026-12-01
 File: PythonTools/weather/providers/__init__.py
 Version: 1.0.0
 Description: Weather Provider Information
"""

from .builders import build_nws_alerts_url, build_nws_url, build_open_meteo_url
from .nws import (
    fetch_current_nws,
    fetch_full_nws,
    fetch_hourly_nws,
    fetch_valid_nws_observation,
    fetch_weekly_nws,
    resolve_nws_meta,
)
from .open_meteo import (
    fetch_current_open_meteo,
    fetch_full_open_meteo,
    fetch_hourly_open_meteo,
    fetch_weekly_open_meteo,
)
from .register import register_providers

__all__ = [
    "build_nws_alerts_url",
    "build_nws_url",
    "build_open_meteo_url",
    "fetch_current_nws",
    "fetch_current_open_meteo",
    "fetch_hourly_nws",
    "fetch_hourly_open_meteo",
    "fetch_valid_nws_observation",
    "fetch_weekly_nws",
    "fetch_weekly_open_meteo",
    "register_providers",
    "resolve_nws_meta",
]