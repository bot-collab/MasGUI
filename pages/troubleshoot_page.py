"""
Troubleshoot page for MAS GUI.
Diagnostic tools and system repair utilities.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QGridLayout
from PyQt6.QtCore import pyqtSignal

from qfluentwidgets import (
    ScrollArea, SimpleCardWidget, SubtitleLabel, BodyLabel,
    StrongBodyLabel, CaptionLabel, PrimaryPushButton, PushButton, FluentIcon
)


class TroubleshootPage(ScrollArea):
    """Troubleshoot page with diagnostic tools."""
    
    run_script = pyqtSignal(str, list, bool)  # script_key, params, interactive
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("troubleshootPage")
        self.setWidgetResizable(True)
        
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(36, 20, 36, 20)
        layout.setSpacing(16)
        self.setWidget(container)
        
        title = SubtitleLabel("Troubleshoot")
        title.setStyleSheet("font-size: 28px; font-weight: 600;")
        layout.addWidget(title)
        
        caption = CaptionLabel("Diagnostic tools to fix activation and system issues")
        caption.setStyleSheet("color: #888; font-size: 13px;")
        layout.addWidget(caption)
        
        layout.addSpacing(8)
        
        # Note
        note_card = SimpleCardWidget(self)
        note_layout = QVBoxLayout(note_card)
        note_layout.setContentsMargins(20, 16, 20, 16)
        note_layout.setSpacing(8)
        
        note_title = StrongBodyLabel("⚠  Important Note")
        note_title.setStyleSheet("color: #d29922; font-size: 14px;")
        note_layout.addWidget(note_title)
        
        note_desc = BodyLabel(
            "The troubleshoot script is interactive and will open in a separate "
            "Command Prompt window. Select the desired repair option from the menu."
        )
        note_desc.setWordWrap(True)
        note_desc.setStyleSheet("color: #aaa; line-height: 1.5;")
        note_layout.addWidget(note_desc)
        
        layout.addWidget(note_card)
        
        # Tools
        tools = [
            ("🔍  Open Troubleshoot Menu",
             "Opens the full troubleshoot menu with options:\n"
             "• DISM RestoreHealth\n"
             "• SFC Scannow\n"
             "• Fix WMI\n"
             "• Fix Licensing\n"
             "• Fix WPA Registry",
             True),
        ]
        
        for label, desc, primary in tools:
            card = SimpleCardWidget(self)
            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(20, 16, 20, 16)
            card_layout.setSpacing(10)
            
            desc_label = BodyLabel(desc)
            desc_label.setWordWrap(True)
            desc_label.setStyleSheet("color: #aaa; line-height: 1.4;")
            card_layout.addWidget(desc_label)
            
            if primary:
                btn = PrimaryPushButton(label, self)
            else:
                btn = PushButton(label, self)
            
            btn.setFixedHeight(40)
            btn.clicked.connect(lambda: self.run_script.emit("troubleshoot", [], True))
            card_layout.addWidget(btn)
            
            layout.addWidget(card)
        
        # Online help
        help_card = SimpleCardWidget(self)
        help_layout = QVBoxLayout(help_card)
        help_layout.setContentsMargins(20, 16, 20, 16)
        help_layout.setSpacing(8)
        
        help_title = StrongBodyLabel("Online Help")
        help_title.setStyleSheet("font-size: 15px;")
        help_layout.addWidget(help_title)
        
        help_desc = CaptionLabel("Visit massgrave.dev/troubleshoot for detailed troubleshooting guides.")
        help_desc.setWordWrap(True)
        help_desc.setStyleSheet("color: #888;")
        help_layout.addWidget(help_desc)
        
        layout.addWidget(help_card)
        layout.addStretch()
