# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC

"""
 Package: RunUpdates
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
 Created: 2026-04-19
 Modified: 2026-12-04
 File: PythonTools/sessions/ssh_sessions.py
 Version: 1.0.0
 Description: Description of this module
"""

from types import SimpleNamespace

import paramiko

from .base_session import BaseSession

class SSHSession(BaseSession):
    """
    Persistent SSH execution session.
    Executor controls lifecycle:
        session = SSHSession(...)
        session.connect()
        session.run(...)
        session.close()
    """

    def __init__(
        self,
        hostname,
        username,
        password=None,
        keyfile=None,
        port=22,
        logger=None,
        sudo_password=None,
        timeout=30,
    ):
        super().__init__(
            logger=logger,
            sudo_password=sudo_password,
        )

        self.hostname = hostname
        self.username = username
        self.password = password
        self.keyfile = keyfile
        self.port = port
        self.timeout = timeout

        self.client: paramiko.SSHClient | None = None
    # ------------------------------------------------------------
    # Connection handling
    # ------------------------------------------------------------
    def connect(self) -> None:
        if self.logger:
            self.logger.debug(
                f"[SSHSession] Connecting to {self.hostname}:{self.port}"
            )

        self.client = paramiko.SSHClient()
        self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        try:
            self.client.connect(
                hostname=self.hostname,
                username=self.username,
                password=self.password,
                key_filename=self.keyfile,
                port=self.port,
                timeout=self.timeout,
            )

            if self.logger:
                self.logger.info(f"[SSHSession] Connected to {self.hostname}")

        except Exception as e:
            if self.logger:
                self.logger.error(f"[SSHSession] Connection failed: {e}")
            raise

    # ------------------------------------------------------------
    # Core execution
    # ------------------------------------------------------------
    def run(
        self,
        command: str,
        use_sudo: bool = False,
        input_text: str | None = None,
    ) -> SimpleNamespace:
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
    ) -> SimpleNamespace:

        client = self._require_client()

    # input_text intentionally unused
        if self.logger:
            mode = "sudo" if use_sudo else "ssh"
            self.logger.debug(f"[SSHSession] Executing ({mode}): {command}")

        if use_sudo:
            sudo_cmd = f"sudo -S {command}"
            stdin, stdout, stderr = client.exec_command(sudo_cmd)
            stdin.write(f"{self.sudo_password}\n")
            stdin.flush()
        else:
            stdin, stdout, stderr = client.exec_command(command)

        out = stdout.read().decode("utf-8").strip()
        err = stderr.read().decode("utf-8").strip()
        code = stdout.channel.recv_exit_status()

        result = SimpleNamespace(
            msg=out,
            code=code,
            err=err,
            stdout=out,
            stderr=err,
            returncode=code,
            as_tuple=(out, code, err),
        )

        if self.logger:
            self.logger.debug(
                f"[SSHSession] Result code={code}, stdout={out}, stderr={err}"
            )

        return result

    def _require_client(self) -> paramiko.SSHClient:
        if self.client is None:
            raise RuntimeError(
                "SSHSession client is not connected"
            )
        return self.client

    # ------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------
    def close(self) -> bool:
        if self.client:
            if self.logger:
                self.logger.debug(f"[SSHSession] Closing connection to {self.hostname}")
            self.client.close()
            self.client = None
            return True
        return False
