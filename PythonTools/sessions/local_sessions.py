# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC

"""
 Package: RunUpdates
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
 Created: 2026-04-19
 Modified: 2026-12-24
 File: PythonTools/sessions/local_sessions.py
 Version: 1.0.0
 Description: Description of this module
"""
# System Libraries

# Project Libraries
from ..net.tools import local_command, sudo_run
from .base_session import BaseSession, CommandResult


class LocalSession(BaseSession):
    """
    Reusable local execution session.
    Provides a unified interface for running commands locally,
    with optional sudo support and injected logging.
    """

    # ------------------------------------------------------------
    # Core execution
    # ------------------------------------------------------------
    def run(
        self,
        command: str,
        use_sudo: bool = False,
        input_text: str | None = None,
    ) -> CommandResult:
        return self.run_command(
            command=command,
            use_sudo=use_sudo,
            input_text=input_text,
        )
    def run_command(
        self,
        command: str,
        use_sudo: bool = False,
        input_text: str | None = None,
    ) -> CommandResult:
        """
        Execute a command locally.

        :param command: Shell command to run.
        :param use_sudo: Whether to run the command with sudo.
        :return: CommandResult
        """

        if self.logger:
            mode = "sudo" if use_sudo else "local"
            self.logger.debug(f"[LocalSession] Executing ({mode}): {command}")

        if use_sudo:
            sudo_result = sudo_run(
                command,
                sudo_password=self.sudo_password,
                input_text=input_text,
            )

            if sudo_result is None:
                result = CommandResult(
                    returncode=1,
                    stdout="",
                    stderr="sudo_run returned None",
                )
            else:
                result = CommandResult(
                    returncode=sudo_result.returncode,
                    stdout=sudo_result.stdout,
                    stderr=sudo_result.stderr,
                )
        else:
            out, code, err = local_command(command)

            result = CommandResult(
                returncode=code,
                stdout=out,
                stderr=err,
            )
    
        if self.logger:
            self.logger.debug(
                f"[LocalSession] Result "
                f"code={result.returncode}, "
                f"stdout={result.stdout}, "
                f"stderr={result.stderr}"
            )
    
        return result

    # ------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------
    def close(self):
        """
        Included for interface compatibility with SSHSession.
        Local sessions do not maintain persistent state.
        """
        if self.logger:
            self.logger.debug("[LocalSession] close() called (no-op)")
        return True
