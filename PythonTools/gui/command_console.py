# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-12-20
 Modified: 2026-12-20
 File: PythonTools/gui/command_console.py
 Version: 1.0.0
 Description: Reusable Qt command-result console for PythonTools.
            A BaseSession may optionally implement::

                run_command_stream(command, *, use_sudo=False, input_text=None,
                                on_stdout=None, on_stderr=None) -> CommandResult

            Callbacks receive text chunks. If unavailable, run_command() is used and
            its output is displayed after completion. The session is owned by the caller.
"""

from PySide6.QtCore import QObject, QThread, Qt, Signal, Slot, QEvent
from PySide6.QtGui import QTextCursor
from PySide6.QtWidgets import (
    QDialog, QHBoxLayout, QLabel, QPlainTextEdit, QPushButton, QVBoxLayout,
    QWidget,
)

from ..sessions import BaseSession

class _CommandWorker(QObject):
    stdout = Signal(str)
    stderr = Signal(str)
    completed = Signal(object)
    error = Signal(str)
    done = Signal()

    def __init__(self, session, command, use_sudo, input_text):
        super().__init__()
        self.session = session
        self.command = command
        self.use_sudo = use_sudo
        self.input_text = input_text

    @Slot()
    def run(self):
        try:
            stream = getattr(self.session, "run_command_stream", None)
            if callable(stream):
                result = stream(
                    self.command,
                    use_sudo=self.use_sudo,
                    input_text=self.input_text,
                    on_stdout=self.stdout.emit,
                    on_stderr=self.stderr.emit,
                )
            else:
                result = self.session.run_command(
                    self.command,
                    use_sudo=self.use_sudo,
                    input_text=self.input_text,
                )
                if result.stdout:
                    self.stdout.emit(result.stdout)
                if result.stderr:
                    self.stderr.emit(result.stderr)
            self.completed.emit(result)
        except Exception as exc:
            self.error.emit(str(exc))
        finally:
            self.done.emit()


class CommandConsole(QDialog):
    """One-command, read-only execution console.

    Run one command per instance. The caller retains ownership of BaseSession.
    While running, the dialog cannot be dismissed. When done, Enter/Return,
    Escape, or the Close button dismisses it.
    """

    started = Signal(str)
    finished = Signal(int)
    failed = Signal(str)

    def __init__(
        self,
        session: BaseSession,
        parent: QWidget | None = None,
        title: str = "Command Console",
    ):
        super().__init__(parent)
        self.session = session
        self._running = False
        self._used = False
        self._thread = None
        self._worker = None
        self.setWindowTitle(title)
        self.resize(760, 460)

        layout = QVBoxLayout(self)
        self.output = QPlainTextEdit(self)
        self.output.setReadOnly(True)
        self.output.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        self.output.installEventFilter(self)
        layout.addWidget(self.output)

        row = QHBoxLayout()
        self.status = QLabel("Ready", self)
        row.addWidget(self.status)
        row.addStretch()
        self.close_button = QPushButton("Close", self)
        self.close_button.clicked.connect(self.close)
        row.addWidget(self.close_button)
        layout.addLayout(row)

    def execute(
        self,
        command: str,
        use_sudo: bool = False,
        input_text: str | None = None,
    ) -> None:
        if self._used:
            raise RuntimeError("CommandConsole instances execute only once")
        if not command or not command.strip():
            raise ValueError("Command cannot be empty")
        self._used = True
        self._running = True
        self.close_button.setEnabled(False)
        self.status.setText("Running...")
        self._append(f"$ {command}\n\n")

        thread = QThread(self)
        worker = _CommandWorker(self.session, command, use_sudo, input_text)
        worker.moveToThread(thread)
        self._thread = thread
        self._worker = worker

        thread.started.connect(worker.run)
        worker.stdout.connect(self._append)
        worker.stderr.connect(self._append)
        worker.completed.connect(self._on_completed)
        worker.error.connect(self._on_error)
        worker.done.connect(thread.quit)
        worker.done.connect(worker.deleteLater)
        thread.finished.connect(self._on_thread_finished)
        thread.finished.connect(thread.deleteLater)
        thread.start()
        self.started.emit(command)

    def clear(self) -> None:
        if self._running:
            raise RuntimeError("Cannot clear while a command is running")
        self.output.clear()

    @Slot(str)
    def _append(self, text: str) -> None:
        cursor = self.output.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        cursor.insertText(text)
        self.output.setTextCursor(cursor)
        self.output.ensureCursorVisible()

    @Slot(object)
    def _on_completed(self, result) -> None:
        code = result.returncode
        self._append(f"\n\nProcess exited with code {code}.\n")
        self.finished.emit(code)

    @Slot(str)
    def _on_error(self, message: str) -> None:
        self._append(f"\n\nExecution failed: {message}\n")
        self.failed.emit(message)

    @Slot()
    def _on_thread_finished(self) -> None:
        self._running = False
        self._thread: QThread | None = None
        self._worker: _CommandWorker | None = None
        self.status.setText("Finished. Press Enter or click Close.")
        self.close_button.setEnabled(True)
        self.output.setFocus()

    def eventFilter(self, watched, event):
        if watched is self.output and event.type() == QEvent.Type.KeyPress:
            if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                if not self._running and self._used:
                    self.close()
                return True
        return super().eventFilter(watched, event)

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            if not self._running and self._used:
                self.close()
            event.accept()
            return
        if self._running and event.key() == Qt.Key.Key_Escape:
            event.accept()
            return
        super().keyPressEvent(event)

    def reject(self) -> None:
        if not self._running:
            super().reject()

    def closeEvent(self, event) -> None:
        if self._running:
            event.ignore()
        else:
            super().closeEvent(event)
