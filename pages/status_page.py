"""
Check Activation Status page for MAS GUI.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout
from PyQt6.QtCore import pyqtSignal

from qfluentwidgets import (
    ScrollArea, SimpleCardWidget, SubtitleLabel, BodyLabel,
    StrongBodyLabel, CaptionLabel, PrimaryPushButton
)


class StatusPage(ScrollArea):
    """Check Activation Status page."""
    
    run_script = pyqtSignal(str, list)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("statusPage")
        self.setWidgetResizable(True)
        
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(36, 20, 36, 20)
        layout.setSpacing(16)
        self.setWidget(container)
        
        title = SubtitleLabel("Check Activation Status")
        title.setStyleSheet("font-size: 28px; font-weight: 600;")
        layout.addWidget(title)
        
        caption = CaptionLabel("View detailed activation status for Windows and Office")
        caption.setStyleSheet("color: #888; font-size: 13px;")
        layout.addWidget(caption)
        
        layout.addSpacing(8)
        
        # Info Card
        info_card = SimpleCardWidget(self)
        info_layout = QVBoxLayout(info_card)
        info_layout.setContentsMargins(20, 16, 20, 16)
        info_layout.setSpacing(10)
        
        desc = BodyLabel(
            "This will run a detailed check of the activation status for all "
            "installed Microsoft products including Windows and Office. "
            "The results will be displayed in the terminal below."
        )
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #aaa; line-height: 1.5;")
        info_layout.addWidget(desc)
        
        layout.addWidget(info_card)
        
        # Action Button
        layout.addSpacing(8)
        
        self._check_btn = PrimaryPushButton("📊  Check Activation Status", self)
        self._check_btn.setFixedHeight(44)
        self._check_btn.setStyleSheet("font-size: 15px; font-weight: 600;")
        self._check_btn.clicked.connect(self._on_check)
        layout.addWidget(self._check_btn)
        
        layout.addStretch()
    
    def _on_check(self):
        self.run_script.emit("check_status", [])
