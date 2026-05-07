"""
Ohook Activation page for MAS GUI.
Permanent Office activation via Ohook method.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import pyqtSignal

from qfluentwidgets import (
    ScrollArea, SimpleCardWidget, SubtitleLabel, BodyLabel,
    StrongBodyLabel, CaptionLabel, PrimaryPushButton, PushButton,
    FluentIcon
)


class OhookPage(ScrollArea):
    """Ohook Activation page."""
    
    run_script = pyqtSignal(str, list)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("ohookPage")
        self.setWidgetResizable(True)
        
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(36, 20, 36, 20)
        layout.setSpacing(16)
        self.setWidget(container)
        
        # Title
        title = SubtitleLabel("Ohook Activation")
        title.setStyleSheet("font-size: 28px; font-weight: 600;")
        layout.addWidget(title)
        
        caption = CaptionLabel("Permanent Office activation using Ohook method")
        caption.setStyleSheet("color: #888; font-size: 13px;")
        layout.addWidget(caption)
        
        layout.addSpacing(8)
        
        # Info Card
        info_card = SimpleCardWidget(self)
        info_layout = QVBoxLayout(info_card)
        info_layout.setContentsMargins(20, 16, 20, 16)
        info_layout.setSpacing(10)
        
        method_title = StrongBodyLabel("How it works")
        method_title.setStyleSheet("font-size: 15px;")
        info_layout.addWidget(method_title)
        
        desc = BodyLabel(
            "Ohook installs a small hook DLL in Office's licensing verification path. "
            "This makes Office believe it's always activated, without connecting to external servers. "
            "The activation is permanent and survives Office updates."
        )
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #aaa; line-height: 1.5;")
        info_layout.addWidget(desc)
        
        # Details
        details = QHBoxLayout()
        details.setSpacing(24)
        
        for label, value, color in [
            ("Supported", "Office 2013-2024", "#58a6ff"),
            ("Period", "Permanent", "#3fb950"),
            ("Internet", "Not required", "#3fb950"),
        ]:
            detail_widget = QWidget()
            dl = QVBoxLayout(detail_widget)
            dl.setContentsMargins(0, 0, 0, 0)
            dl.setSpacing(2)
            lbl = CaptionLabel(label)
            lbl.setStyleSheet("color: #666; font-size: 11px;")
            dl.addWidget(lbl)
            val = StrongBodyLabel(value)
            val.setStyleSheet(f"color: {color}; font-size: 13px;")
            dl.addWidget(val)
            details.addWidget(detail_widget)
        
        details.addStretch()
        info_layout.addLayout(details)
        
        layout.addWidget(info_card)
        
        # Action Buttons
        layout.addSpacing(8)
        
        self._activate_btn = PrimaryPushButton("📎  Activate Office", self)
        self._activate_btn.setFixedHeight(44)
        self._activate_btn.setStyleSheet("font-size: 15px; font-weight: 600;")
        self._activate_btn.clicked.connect(self._on_activate)
        layout.addWidget(self._activate_btn)
        
        self._uninstall_btn = PushButton("Uninstall Ohook", self)
        self._uninstall_btn.setFixedHeight(36)
        self._uninstall_btn.clicked.connect(self._on_uninstall)
        layout.addWidget(self._uninstall_btn)
        
        layout.addStretch()
    
    def _on_activate(self):
        self.run_script.emit("ohook", ["/Ohook"])
    
    def _on_uninstall(self):
        self.run_script.emit("ohook", ["/Ohook-Uninstall"])
