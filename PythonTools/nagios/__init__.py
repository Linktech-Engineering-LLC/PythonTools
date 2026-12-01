# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
 Created: 2026-06-17
 Modified: 2026-12-01
 File: PythonTools/nagios/__init__.py
 Version: 1.0.0
 Description: Package library for the nagios module
"""
from PythonTools import __version__

from .banners import (
    SAFE_START_KEYS,
    _fmt,
    cert_banner,
    end_banner,
    html_banner,
    log_interface,
    result_banner,
    start_banner,
)
from .helpers import should_output
from .mode import (
    MODE_MAP,
    FlagNames,
    Flags,
)
from .output import (
    critical_exit,
    early_exit,
    nagios_priority,
    nagios_summary,
    ok_exit,
    unknown_exit,
    warning_exit,
)
from .parser import BaseNagiosParser
from .result import build_result_object
from .runtime import (
    build_version_string,
    format_runtime_info,
    get_runtime_info,
)
from .states import (
    CRITICAL,
    OK,
    STATE_NAMES,
    UNKNOWN,
    WARNING,
)

__all__ = [
    "CRITICAL",
    "MODE_MAP",
    "OK",
    "SAFE_START_KEYS",
    "STATE_NAMES",
    "UNKNOWN",
    "WARNING",
    "BaseNagiosParser",
    "FlagNames",
    "Flags",
    "_fmt",
    "build_version_string",
    "cert_banner",
    "critical_exit",
    "early_exit",
    "end_banner",
    "format_runtime_info",
    "get_runtime_info",
    "html_banner",
    "log_interface",
    "nagios_priority",
    "nagios_summary",
    "ok_exit",
    "result_banner",
    "start_banner",
    "unknown_exit",
    "warning_exit",
]