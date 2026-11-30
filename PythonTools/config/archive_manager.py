# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-11-30
Modified: 2026-11-30
 File: PythonTools/config/archive_manager.py
 Version: 1.0.0
 Description: Archive management services
"""

from __future__ import annotations

import gzip
import os
import socket
from datetime import datetime
from pathlib import Path
from typing import ClassVar

import yaml

from .archive_entry import ArchiveEntry
from .archive_exceptions import (
    ArchiveCreationError,
    ArchiveLoadError,
    ArchiveMetadataError,
    ArchiveNotFoundError,
    ArchiveRetentionError,
)


class ArchiveManager:
    """
    Archive management services.

    Request Format:

    {
        "title": "Cron Archive",
        "key": "cron",
        "backups": {
            "max_versions": 10,
            "compress": True,
        },
        "path": "~/backups/taskscheduler",
        "source": "TaskScheduler",
        "username": "root",
        "version": 1,
        "content": "..."
    }
    """

    REQUIRED_METADATA: ClassVar[set[str]] = {
        "title",
        "subsystem",
        "source",
        "hostname",
        "username",
        "timestamp",
        "version",
    }

    def __init__(
        self,
        logger=None,
    ):
        self.logger = logger
    # ------------------------------------------------------------------
    # Logging
    # ------------------------------------------------------------------

    def _log(
        self,
        level: str,
        message: str,
    ) -> None:
        """
        Write a message to the configured logger.

        Parameters
        ----------
        level:
            Logger level name.
        message:
            Message to write.
        """

        if self.logger is None:
            return

        handler = getattr(
            self.logger,
            level.lower(),
            None,
        )

        if callable(handler):
            handler(message)

    # ------------------------------------------------------------------
    # Validation
    # ------------------------------------------------------------------

    def _validate_request(
        self,
        request: dict,
    ) -> None:
        """
        Validate an archive request.
        """

        required_fields = {
            "title",
            "key",
            "backups",
            "path",
            "source",
            "username",
            "content",
        }

        missing = (
            required_fields
            - set(request.keys())
        )

        if missing:
            raise ArchiveCreationError(
                "Missing request fields: "
                + ", ".join(
                    sorted(missing)
                )
            )

        backups = request["backups"]

        if not isinstance(
            backups,
            dict,
        ):
            raise ArchiveCreationError(
                "'backups' must be a dictionary"
            )

        if "max_versions" not in backups:
            raise ArchiveCreationError(
                "Missing backup setting: "
                "max_versions"
            )

        if "compress" not in backups:
            raise ArchiveCreationError(
                "Missing backup setting: "
                "compress"
            )

    def _validate_metadata(
        self,
        metadata: dict,
    ) -> None:
        """
        Validate archive metadata.
        """

        if not isinstance(
            metadata,
            dict,
        ):
            raise ArchiveMetadataError(
                "Metadata block is not a dictionary"
            )

        missing = (
            self.REQUIRED_METADATA
            - set(metadata.keys())
        )

        if missing:
            raise ArchiveMetadataError(
                "Missing metadata fields: "
                + ", ".join(
                    sorted(missing)
                )
            )

    def _validate_document(
        self,
        document: dict,
    ) -> None:
        """
        Validate a loaded archive document.
        """

        if not isinstance(
            document,
            dict,
        ):
            raise ArchiveLoadError(
                "Archive document is not valid"
            )

        if "metadata" not in document:
            raise ArchiveLoadError(
                "Archive metadata missing"
            )

        if "content" not in document:
            raise ArchiveLoadError(
                "Archive content missing"
            )

        self._validate_metadata(
            document["metadata"]
        )
    # ------------------------------------------------------------------
    # Filesystem Helpers
    # ------------------------------------------------------------------

    def _build_archive_dir(
        self,
        archive_root: str | Path,
        key: str,
    ) -> Path:
        """
        Build and create the archive directory.

        Example:

            ~/backups/taskscheduler
                └── cron
        """

        archive_dir = (
            Path(archive_root)
            .expanduser()
            .resolve()
            / key
        )

        archive_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        return archive_dir

    def _build_filename(
        self,
        key: str,
        timestamp: datetime,
        compress: bool,
    ) -> str:
        """
        Build an archive filename.
        """

        filename = (
            f"{key}_"
            f"{timestamp.strftime('%Y%m%d_%H%M%S')}"
            ".yaml"
        )

        if compress:
            filename += ".gz"

        return filename

    def _atomic_write(
        self,
        target: Path,
        content: str,
        compress: bool,
    ) -> None:
        """
        Atomically write an archive file.

        Archive creation shall never expose a
        partially written archive.
        """

        temp_path = Path(
            f"{target}.tmp"
        )

        try:

            if compress:

                with gzip.open(
                    temp_path,
                    "wt",
                    encoding="utf-8",
                ) as handle:
                    handle.write(content)

            else:

                temp_path.write_text(
                    content,
                    encoding="utf-8",
                )

            #
            # Flush file contents
            #
            with open(
                temp_path,
                "rb",
            ) as handle:
                os.fsync(
                    handle.fileno()
                )

            #
            # Atomic replace
            #
            temp_path.replace(
                target
            )

        except Exception:

            temp_path.unlink(
                missing_ok=True
            )

            raise

    def _load_document(
        self,
        path: Path,
    ) -> dict:
        """
        Load an archive document.
        """

        try:

            if path.name.endswith(
                ".yaml.gz"
            ):

                with gzip.open(
                    path,
                    "rt",
                    encoding="utf-8",
                ) as handle:

                    document = yaml.safe_load(
                        handle
                    )

            else:

                document = yaml.safe_load(
                    path.read_text(
                        encoding="utf-8"
                    )
                )

        except Exception as exc:

            raise ArchiveLoadError(
                f"Unable to load archive: {path}"
            ) from exc

        self._validate_document(
            document
        )

        return document

    def _build_metadata(
        self,
        request: dict,
        timestamp: datetime,
    ) -> dict:
        """
        Build archive metadata.
        """

        return {
            "title": request["title"],
            "subsystem": request["key"],
            "source": request["source"],
            "hostname": socket.gethostname(),
            "username": request["username"],
            "timestamp": timestamp.isoformat(),
            "version": request.get(
                "version",
                1,
            ),
        }
    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def archive(
        self,
        request: dict,
    ) -> ArchiveEntry:
        """
        Archive content.

        Request Format:

        {
            "title": "Cron Archive",
            "key": "cron",
            "backups": {
                "max_versions": 10,
                "compress": True,
            },
            "path": "~/backups/taskscheduler",
            "source": "TaskScheduler",
            "username": "root",
            "version": 1,
            "content": "..."
        }
        """

        self._validate_request(
            request
        )

        key = request["key"]

        backup_cfg = request["backups"]

        max_versions = int(
            backup_cfg.get(
                "max_versions",
                0,
            )
        )

        compress = bool(
            backup_cfg.get(
                "compress",
                False,
            )
        )

        if max_versions <= 0:
            raise ArchiveCreationError(
                f"Archiving disabled for '{key}'"
            )

        timestamp = datetime.now()

        archive_dir = (
            self._build_archive_dir(
                request["path"],
                key,
            )
        )

        filename = (
            self._build_filename(
                key=key,
                timestamp=timestamp,
                compress=compress,
            )
        )

        archive_file = (
            archive_dir / filename
        )

        metadata = (
            self._build_metadata(
                request=request,
                timestamp=timestamp,
            )
        )

        document = {
            "metadata": metadata,
            "content": request["content"],
        }

        try:

            yaml_text = yaml.safe_dump(
                document,
                allow_unicode=True,
                sort_keys=False,
            )

            self._atomic_write(
                target=archive_file,
                content=yaml_text,
                compress=compress,
            )

            self.purge(
                archive_dir=archive_dir,
                max_versions=max_versions,
            )

            self._log(
                "info",
                f"Archive created: "
                f"{archive_file}"
            )

            return ArchiveEntry(
                subsystem=key,
                filename=filename,
                path=archive_file,
                timestamp=timestamp,
                size=archive_file.stat().st_size,
                compressed=compress,
            )

        except Exception as exc:

            raise ArchiveCreationError(
                f"Unable to create archive: "
                f"{archive_file}"
            ) from exc
    def get_history(
        self,
        archive_root: str | Path,
        key: str,
    ) -> list[ArchiveEntry]:
        """
        Return archive history sorted newest first.
        """

        archive_dir = (
            Path(archive_root)
            .expanduser()
            .resolve()
            / key
        )

        if not archive_dir.exists():
            return []

        entries: list[ArchiveEntry] = []

        for path in archive_dir.iterdir():

            if not path.is_file():
                continue

            if not (
                path.name.endswith(".yaml")
                or path.name.endswith(".yaml.gz")
            ):
                continue

            stat = path.stat()

        entries.append(
            ArchiveEntry(
                subsystem=key,
                filename=path.name,
                path=path,
                timestamp=datetime.fromtimestamp(
                    stat.st_mtime
                ),
                size=stat.st_size,
                compressed=path.name.endswith(
                    ".gz"
                ),
            )
        )
        entries.sort(
            key=lambda entry: entry.timestamp,
            reverse=True,
        )

        return entries

    def has_history(
        self,
        archive_root: str | Path,
        key: str,
    ) -> bool:
        """
        Return True when archives exist.
        """

        return bool(
            self.get_history(
                archive_root=archive_root,
                key=key,
            )
        )
    def load_archive(
        self,
        entry: ArchiveEntry,
    ) -> str:
        """
        Load archive content.

        Returns the archived content section only.
        """

        if not entry.path.exists():
            raise ArchiveNotFoundError(
                f"Archive not found: {entry.path}"
            )

        document = self._load_document(
            entry.path
        )

        self._log(
            "info",
            f"Archive loaded: {entry.filename}"
        )

        return str(
            document["content"]
        )
    def load_metadata(
        self,
        entry: ArchiveEntry,
    ) -> dict:
        """
        Load archive metadata.

        Returns the metadata section only.
        """

        if not entry.path.exists():
            raise ArchiveNotFoundError(
                f"Archive not found: {entry.path}"
            )

        document = self._load_document(
            entry.path
        )

        metadata = document["metadata"]

        self._log(
            "info",
            f"Archive metadata loaded: "
            f"{entry.filename}"
        )

        return metadata
    def delete_archive(
        self,
        entry: ArchiveEntry,
    ) -> None:
        """
        Delete a specific archive.
        """

        if not entry.path.exists():
            raise ArchiveNotFoundError(
                f"Archive not found: {entry.path}"
            )

        try:

            entry.path.unlink()

            self._log(
                "info",
                f"Archive deleted: "
                f"{entry.filename}"
            )

        except Exception as exc:

            raise ArchiveLoadError(
                f"Unable to delete archive: "
                f"{entry.path}"
            ) from exc
    def purge(
        self,
        archive_dir: Path,
        max_versions: int,
    ) -> None:
        """
        Apply archive retention policy.

        Newest archives are retained.
        Oldest archives exceeding the retention
        count are deleted.
        """

        if max_versions <= 0:
            return

        try:

            archives = []

            for path in archive_dir.iterdir():

                if not path.is_file():
                    continue

                if not (
                    path.name.endswith(".yaml")
                    or path.name.endswith(".yaml.gz")
                ):
                    continue

                archives.append(path)

            archives.sort(
                key=lambda path: (
                    path.stat().st_mtime
                ),
                reverse=True,
            )

            for archive in archives[
                max_versions:
            ]:

                archive.unlink(
                    missing_ok=True
                )

                self._log(
                    "info",
                    f"Purged archive: "
                    f"{archive.name}"
                )

        except Exception as exc:

            raise ArchiveRetentionError(
                f"Retention cleanup failed: "
                f"{archive_dir}"
            ) from exc