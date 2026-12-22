# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-12-22
 Modified: 2026-12-22
 File: PythonTools/gui/auto_height.py
 Version: 1.0.0
 Description: Module description here
"""

from PySide6.QtWidgets import QPlainTextEdit


def adjust_plain_text_height(
    editor: QPlainTextEdit,
    minimum_lines: int = 1,
    maximum_lines: int = 8,
) -> None:
    """
    Resize a QPlainTextEdit according to its line count.

    The editor grows between minimum_lines and maximum_lines.
    """

    minimum_lines = max(1, minimum_lines)
    maximum_lines = max(minimum_lines, maximum_lines)

    line_count = max(
        minimum_lines,
        min(editor.document().blockCount(), maximum_lines),
    )

    line_height = editor.fontMetrics().lineSpacing()

    margins = editor.contentsMargins()

    height = (
        line_count * line_height
        + margins.top()
        + margins.bottom()
        + editor.frameWidth() * 2
        + 8
    )

    editor.setFixedHeight(height)