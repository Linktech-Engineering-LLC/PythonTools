# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-08-09
 Modified: 2026-12-01
 File: PythonTools/weather/providers.py
 Version: 1.0.0
 Description: Module description here
"""
from collections.abc import Callable
from typing import TypedDict


class WeatherProvider(TypedDict, total=False):
    base: str
    supports: list[str]

    fetch_current: Callable
    fetch_hourly: Callable
    fetch_weekly: Callable
    fetch_full: Callable
    
WEATHER_PROVIDERS: dict[str, WeatherProvider] = {
    "open-meteo": {
        "base": "https://api.open-meteo.com/v1/forecast",
        "supports": ["current", "hourly", "weekly", "full"],
    },
    "nws": {
        "base": "https://api.weather.gov",
        "supports": ["current", "hourly", "weekly", "full"],
    }
}
