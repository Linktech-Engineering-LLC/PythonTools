# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Leon McClatchey, Linktech Engineering LLC
"""
 Package: PythonTools
 Author: Leon McClatchey
 Company: Linktech Engineering LLC
Created: 2026-12-22
 Modified: 2026-12-23
 File: PythonTools/gui/auto_height.py
 Version: 1.0.0
 Description: Module description here
"""

from PySide6.QtWidgets import (
    QListWidget,
    QPlainTextEdit,
    QSizePolicy,
)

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
    
def adjust_list_widget_height(
    widget: QListWidget,
    minimum_rows: int = 1,
    maximum_rows: int = 8,
) -> None:
    """
    Adjust a QListWidget's height based on its item count.

    The widget displays at least minimum_rows and at most
    maximum_rows, scrolling when additional items exist.
    """

    if minimum_rows < 1:
        raise ValueError("minimum_rows must be at least 1")

    if maximum_rows < minimum_rows:
        raise ValueError(
            "maximum_rows must be greater than or equal to minimum_rows"
        )

    count = widget.count()

    row_height = widget.sizeHintForRow(0)

    if row_height <= 0:
        row_height = widget.fontMetrics().height() + 6

    visible_rows = max(
        minimum_rows,
        min(count, maximum_rows),
    )

    height = (
        visible_rows * row_height
        + 2 * widget.frameWidth()
        + 4
    )

    widget.setSizePolicy(
        QSizePolicy.Policy.Expanding,
        QSizePolicy.Policy.Fixed,
    )

    widget.setFixedHeight(height)