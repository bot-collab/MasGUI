"""
Terminal widget for MAS GUI.
Displays real-time output from script execution with color coding.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, QApplication
from PyQt6.QtCore import Qt, pyqtSlot
from PyQt6.QtGui import QFont, QTextCharFormat, QColor, QTextCursor

try:
    from qfluentwidgets import (
        PushButton, ToolButton, ProgressBar,
        SubtitleLabel, FluentIcon, isDarkTheme
    )
except ImportError:
    from PyQt6.QtWidgets import QPushButton as PushButton


class TerminalWidget(QWidget):
    """
    Terminal-like widget that displays script output with color coding.
    Styled to look like Windows Terminal with a dark background.
    """
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
        self._is_busy = False
    
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 8, 0, 0)
        layout.setSpacing(4)
        
        # Header bar
        header = QHBoxLayout()
        header.setContentsMargins(12, 0, 12, 0)
        
        self._title = SubtitleLabel("Terminal Output")
        self._title.setStyleSheet("font-size: 13px; color: #888;")
        header.addWidget(self._title)
        
        header.addStretch()
        
        # Progress bar (hidden by default)
        self._progress = ProgressBar(self)
        self._progress.setRange(0, 0)  # Indeterminate
        self._progress.setFixedHeight(3)
        self._progress.setVisible(False)
        
        # Buttons
        self._copy_btn = ToolButton(FluentIcon.COPY, self)
        self._copy_btn.setToolTip("Copy output")
        self._copy_btn.clicked.connect(self._copy_output)
        self._copy_btn.setFixedSize(30, 30)
        header.addWidget(self._copy_btn)
        
        self._clear_btn = ToolButton(FluentIcon.DELETE, self)
        self._clear_btn.setToolTip("Clear terminal")
        self._clear_btn.clicked.connect(self.clear)
        self._clear_btn.setFixedSize(30, 30)
        header.addWidget(self._clear_btn)
        
        self._stop_btn = PushButton("Stop", self)
        self._stop_btn.setFixedSize(60, 30)
        self._stop_btn.setEnabled(False)
        header.addWidget(self._stop_btn)
        
        layout.addLayout(header)
        layout.addWidget(self._progress)
        
        # Terminal text area
        self._text_edit = QTextEdit(self)
        self._text_edit.setReadOnly(True)
        self._text_edit.setFont(QFont("Cascadia Code, Consolas, Courier New", 10))
        self._text_edit.setStyleSheet("""
            QTextEdit {
                background-color: #0d1117;
                color: #c9d1d9;
                border: 1px solid #30363d;
                border-radius: 8px;
                padding: 12px;
                selection-background-color: #264f78;
            }
        """)
        self._text_edit.setMinimumHeight(140)
        
        layout.addWidget(self._text_edit)
    
    @property
    def stop_button(self):
        """Access the stop button to connect external signals."""
        return self._stop_btn
    
    def set_busy(self, busy):
        """Set the terminal busy state (shows/hides progress bar)."""
        self._is_busy = busy
        self._progress.setVisible(busy)
        self._stop_btn.setEnabled(busy)
        if busy:
            self._title.setText("Terminal Output — Running...")
            self._title.setStyleSheet("font-size: 13px; color: #58a6ff;")
        else:
            self._title.setText("Terminal Output")
            self._title.setStyleSheet("font-size: 13px; color: #888;")
    
    @pyqtSlot(str)
    def append_output(self, text):
        """Append a line of output with automatic color detection."""
        fmt = QTextCharFormat()
        
        # Color coding based on content
        text_lower = text.lower()
        if any(w in text_lower for w in ['successful', '✓', 'permanently activated', 'success']):
            fmt.setForeground(QColor("#3fb950"))  # Green
        elif any(w in text_lower for w in ['failed', '✗', 'error', 'not found', 'aborting']):
            fmt.setForeground(QColor("#f85149"))  # Red
        elif any(w in text_lower for w in ['warning', '⚠', 'caution']):
            fmt.setForeground(QColor("#d29922"))  # Yellow/Orange
        elif any(w in text_lower for w in ['check', 'info', '▶', 'initializing', 'processing']):
            fmt.setForeground(QColor("#58a6ff"))  # Blue
        elif text.startswith("─"):
            fmt.setForeground(QColor("#484f58"))  # Dim separator
        else:
            fmt.setForeground(QColor("#c9d1d9"))  # Default gray
        
        cursor = self._text_edit.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        cursor.insertText(text + "\n", fmt)
        
        # Auto-scroll to bottom
        self._text_edit.setTextCursor(cursor)
        self._text_edit.ensureCursorVisible()
    
    @pyqtSlot(str)
    def append_error(self, text):
        """Append an error line in red."""
        fmt = QTextCharFormat()
        fmt.setForeground(QColor("#f85149"))
        
        cursor = self._text_edit.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        cursor.insertText(text + "\n", fmt)
        self._text_edit.setTextCursor(cursor)
        self._text_edit.ensureCursorVisible()
    
    def clear(self):
        """Clear the terminal output."""
        self._text_edit.clear()
    
    def _copy_output(self):
        """Copy all terminal output to clipboard."""
        text = self._text_edit.toPlainText()
        clipboard = QApplication.clipboard()
        clipboard.setText(text)
    
    def get_text(self):
        """Get all terminal text."""
        return self._text_edit.toPlainText()
