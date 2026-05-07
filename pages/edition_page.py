"""
Change Edition page for MAS GUI.
Change Windows or Office edition (opens in external CMD).
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import pyqtSignal

from qfluentwidgets import (
    ScrollArea, SimpleCardWidget, SubtitleLabel, BodyLabel,
    StrongBodyLabel, CaptionLabel, PrimaryPushButton, PushButton,
    SegmentedWidget, FluentIcon
)


class EditionPage(ScrollArea):
    """Change Edition page."""
    
    run_script = pyqtSignal(str, list, bool)  # script_key, params, interactive
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("editionPage")
        self.setWidgetResizable(True)
        
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(36, 20, 36, 20)
        layout.setSpacing(16)
        self.setWidget(container)
        
        title = SubtitleLabel("Change Edition")
        title.setStyleSheet("font-size: 28px; font-weight: 600;")
        layout.addWidget(title)
        
        caption = CaptionLabel("Change Windows or Office edition")
        caption.setStyleSheet("color: #888; font-size: 13px;")
        layout.addWidget(caption)
        
        layout.addSpacing(8)
        
        # Note card
        note_card = SimpleCardWidget(self)
        note_layout = QVBoxLayout(note_card)
        note_layout.setContentsMargins(20, 16, 20, 16)
        note_layout.setSpacing(8)
        
        note_title = StrongBodyLabel("⚠  Important Note")
        note_title.setStyleSheet("color: #d29922; font-size: 14px;")
        note_layout.addWidget(note_title)
        
        note_desc = BodyLabel(
            "These scripts are interactive and require user input during execution. "
            "They will open in a separate Command Prompt window where you can "
            "select your desired edition from the available options."
        )
        note_desc.setWordWrap(True)
        note_desc.setStyleSheet("color: #aaa; line-height: 1.5;")
        note_layout.addWidget(note_desc)
        
        layout.addWidget(note_card)
        
        # Windows Edition Card
        win_card = SimpleCardWidget(self)
        win_layout = QVBoxLayout(win_card)
        win_layout.setContentsMargins(20, 16, 20, 16)
        win_layout.setSpacing(10)
        
        win_title = StrongBodyLabel("Change Windows Edition")
        win_title.setStyleSheet("font-size: 15px;")
        win_layout.addWidget(win_title)
        
        win_desc = CaptionLabel(
            "Change your Windows edition (e.g., Home to Pro). "
            "Supported on Windows 7/8/8.1/10/11."
        )
        win_desc.setWordWrap(True)
        win_desc.setStyleSheet("color: #888;")
        win_layout.addWidget(win_desc)
        
        win_btn = PrimaryPushButton("🔄  Change Windows Edition", self)
        win_btn.setFixedHeight(40)
        win_btn.clicked.connect(lambda: self.run_script.emit("change_windows", [], True))
        win_layout.addWidget(win_btn)
        
        layout.addWidget(win_card)
        
        # Office Edition Card
        off_card = SimpleCardWidget(self)
        off_layout = QVBoxLayout(off_card)
        off_layout.setContentsMargins(20, 16, 20, 16)
        off_layout.setSpacing(10)
        
        off_title = StrongBodyLabel("Change Office Edition")
        off_title.setStyleSheet("font-size: 15px;")
        off_layout.addWidget(off_title)
        
        off_desc = CaptionLabel(
            "Change your Office edition, add/remove apps, or change update channel. "
            "Requires Office C2R 2016 or later."
        )
        off_desc.setWordWrap(True)
        off_desc.setStyleSheet("color: #888;")
        off_layout.addWidget(off_desc)
        
        off_btn = PrimaryPushButton("🔄  Change Office Edition", self)
        off_btn.setFixedHeight(40)
        off_btn.clicked.connect(lambda: self.run_script.emit("change_office", [], True))
        off_layout.addWidget(off_btn)
        
        layout.addWidget(off_card)
        layout.addStretch()
