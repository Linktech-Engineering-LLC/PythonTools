# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-08-09
 Modified: 2026-12-01
 File: PythonTools/weather/__init__.py
 Version: 1.0.0
 Description: Module description here
"""

from .alerts import (
    collect_alert_icons,
    fetch_cached_alerts,
    generate_alert_svg,
    normalize_alerts,
)
from .codes import WEATHER_CODES, collect_weather_icons, map_context, map_icon
from .formatters import fmt_clouds, fmt_precip, fmt_temp, fmt_wind
from .indexes import (
    compute_feels_like,
    compute_heat_index,
    compute_humidex,
    compute_indexes_from_fields,
    compute_mixing_ratio,
    compute_wet_bulb,
    compute_wind_chill,
)
from .normalize import (
    convert_units_mode_aware,
    infer_precip_components,
    infer_precip_type,
    map_precipitation,
    merge_daily_periods,
    normalize_gridpoint_precip,
    normalize_gusts_kph_mph,
    normalize_index_fields,
    normalize_output,
    reorder_hourly_current_first,
)
from .registry import WEATHER_PROVIDERS
from .types import Precipitation, WeatherIndexes

__all__ = [
    "WEATHER_PROVIDERS",
    "WeatherIndexes",
    "collect_alert_icons",
    "collect_weather_icons",
    "compute_feels_like",
    "compute_heat_index",
    "compute_humidex",
    "compute_indexes_from_fields",
    "compute_wet_bulb",
    "compute_wind_chill",
    "convert_units_mode_aware",
    "fetch_cached_alerts",
    "fmt_clouds",
    "fmt_precip",
    "fmt_temp",
    "fmt_wind",
    "generate_alert_svg",
    "map_context",
    "map_icon",
    "merge_daily_periods",
    "normalize_alerts",
    "normalize_index_fields",
    "normalize_output",
    "reorder_hourly_current_first"
]