# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-12-22
 Modified: 2026-12-22
 File: PythonTools/system/systemd/__init__.py
 Version: 1.0.0
 Description: Module description here
"""

from .normalize import normalize_systemd_result
from .validation import validate_timespan

__all__ = [
    "normalize_systemd_result",
    "validate_timespan"
]
