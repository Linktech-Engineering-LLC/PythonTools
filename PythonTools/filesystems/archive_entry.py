# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-11-30
 Modified: 2026-12-01
 File: PythonTools/filesystems/archive_entry.py
 Version: 1.0.0
 Description: Module description here
"""
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


@dataclass(slots=True)
class ArchiveEntry:
    subsystem: str
    filename: str
    path: Path
    timestamp: datetime
    size: int
    compressed: bool
