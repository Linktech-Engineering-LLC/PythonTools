# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC

"""
 Package: TaskScheduler
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
 Created: 2026-12-22
 Modified: 2026-12-22
 File: PythonTools/system/systemd/validation.py
 Version: 1.0.0
 Description: Description of this module
"""

import shlex

from ...sessions import BaseSession


def validate_timespan(
    session: BaseSession,
    value: str,
) -> tuple[bool, str]:
    """
    Validate a systemd duration using the configured session.

    Supports LocalSession and RemoteSession.
    """

    value = value.strip()

    if not value:
        return False, "Duration cannot be empty."

    command = (
        "systemd-analyze timespan "
        f"{shlex.quote(value)}"
    )

    result = session.run_command(command)

    if result.returncode != 0:
        return (
            False,
            result.stderr.strip()
            or f"Invalid systemd duration: {value}",
        )

    return True, result.stdout.strip()