# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-10-08
 Modified: 2026-12-24
 File: PythonTools/system/env/__init__.py
 Version: 1.0.0
 Description: Module description here
"""

from .distro import resolve_distro
from .modes import (
    get_environment,
    get_os_details,
    get_os_family,
    is_dev_mode,
    is_frozen,
)
from .osinfo import (
    get_architecture,
    get_linux_flavor,
    get_macos_version,
    get_unix_flavor,
    get_windows_flavor,
    is_linux,
    is_macos,
    is_windows,
    resolve_xdg,
)
from .userinfo import get_current_user

__all__ = [
    "get_environment",
    "resolve_distro",
    "resolve_xdg"
]
