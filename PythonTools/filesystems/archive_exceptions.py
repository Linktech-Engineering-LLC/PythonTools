# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-11-30
 Modified: 2026-12-01
 File: PythonTools/filesystems/archive_exceptions.py
 Version: 1.0.0
 Description: Module description here
"""

class ArchiveError(Exception):
    pass


class ArchiveConfigurationError(ArchiveError):
    pass


class ArchiveCreationError(ArchiveError):
    pass

class ArchiveUnchangedError(
    ArchiveCreationError
):
    """Archive skipped because content is unchanged."""

class ArchiveNotFoundError(ArchiveError):
    pass


class ArchiveLoadError(ArchiveError):
    pass


class ArchiveMetadataError(ArchiveError):
    pass


class ArchiveRetentionError(ArchiveError):
    pass