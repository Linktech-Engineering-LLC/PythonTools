# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-12-04
 Modified: 2026-12-06
 File: PythonTools/sessions/base_session.py
 Version: 1.0.0
 Description: The Parent Base Session from Which All Sessions are derived
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from types import SimpleNamespace

@dataclass
class CommandResult:
    returncode: int
    stdout: str = ""
    stderr: str = ""

class BaseSession(ABC):

    def __init__(
        self,
        logger=None,
        sudo_password: str | None = None,
    ):
        self.logger = logger
        self.sudo_password = sudo_password

    @abstractmethod
    def run_command(
        self,
        command: str,
        use_sudo: bool = False,
        input_text: str | None = None,
    ) -> CommandResult:
        pass

    @abstractmethod
    def close(self) -> bool:
        pass
