# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-08-03
 Modified: 2026-12-01
 File: PythonTools/location/__init__.py
 Version: 1.0.0
 Description: 
--------------------

Shared geographic utilities for PythonTools, NMS_Tools, BotScanner, and
other modules that require location normalization, lookup, or provider
metadata.

Public API:
    US_STATES              – mapping of US state codes → full names
    STATE_NAME_TO_CODE     – mapping of full names → state codes

    COUNTRIES              – mapping of country codes → full names
    COUNTRY_NAME_TO_CODE   – mapping of full names → country codes

    normalize_state()      – normalize state names/codes
    normalize_country()    – normalize country names/codes
    normalize_zip()        – normalize ZIP/postal codes

    GeoPoint               – latitude/longitude pair
    LocationInfo           – structured location record

    PROVIDERS              – registry of geolocation/weather providers
"""

from .countries import COUNTRIES, COUNTRY_NAME_TO_CODE
from .geo_types import GeoPoint, LocationInfo
from .normalize import (
    format_resolved_name,
    normalize_city,
    normalize_city_name,
    normalize_country,
    normalize_state,
    normalize_zip,
)
from .providers import (
    LOCATION_PROVIDERS,
    ProviderError,
    build_location_url,
    reverse_geocode,
)
from .resolve import LocationInfo, LocationNotFoundError, resolve_location
from .us_states import STATE_NAME_TO_CODE, US_STATES
from .validate import validate_location_input

__all__ = [
    "COUNTRIES",
    "COUNTRY_NAME_TO_CODE",
    "LOCATION_PROVIDERS",
    "STATE_NAME_TO_CODE",
    "US_STATES",
    "GeoPoint",
    "LocationInfo",
    "LocationNotFoundError",
    "ProviderError",
    "format_resolved_name",
    "normalize_city",
    "normalize_city_name",
    "normalize_country",
    "normalize_state",
    "normalize_zip",
    "resolve_location",
    "validate_location_input",
]
