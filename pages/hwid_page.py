"""
HWID Activation page for MAS GUI.
Permanent Windows 10/11 activation via Hardware ID.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import pyqtSignal

from qfluentwidgets import (
    ScrollArea, SimpleCardWidget, SubtitleLabel, BodyLabel,
    StrongBodyLabel, CaptionLabel, PrimaryPushButton,
    SwitchButton, InfoBar, InfoBarPosition, FluentIcon, IconWidget
)


class HWIDPage(ScrollArea):
    """HWID Activation page."""
    
    run_script = pyqtSignal(str, list)  # script_key, parameters
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("hwidPage")
        self.setWidgetResizable(True)
        
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(36, 20, 36, 20)
        layout.setSpacing(16)
        self.setWidget(container)
        
        # Title
        title = SubtitleLabel("HWID Activation")
        title.setStyleSheet("font-size: 28px; font-weight: 600;")
        layout.addWidget(title)
        
        caption = CaptionLabel("Permanent Windows 10/11 activation using Hardware ID digital license")
        caption.setStyleSheet("color: #888; font-size: 13px;")
        layout.addWidget(caption)
        
        layout.addSpacing(8)
        
        # Info Card
        info_card = SimpleCardWidget(self)
        info_layout = QVBoxLayout(info_card)
        info_layout.setContentsMargins(20, 16, 20, 16)
        info_layout.setSpacing(10)
        
        # Method info
        method_title = StrongBodyLabel("How it works")
        method_title.setStyleSheet("font-size: 15px;")
        info_layout.addWidget(method_title)
        
        desc = BodyLabel(
            "HWID activation links a digital license to your hardware ID. "
            "This is a permanent activation — even if you reinstall Windows, "
            "it will automatically reactivate when connected to the internet."
        )
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #aaa; line-height: 1.5;")
        info_layout.addWidget(desc)
        
        # Details row
        details = QHBoxLayout()
        details.setSpacing(24)
        
        for label, value, color in [
            ("Supported", "Windows 10/11", "#58a6ff"),
            ("Period", "Permanent", "#3fb950"),
            ("Internet", "Required", "#d29922"),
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
        
        # Options Card
        options_card = SimpleCardWidget(self)
        options_layout = QVBoxLayout(options_card)
        options_layout.setContentsMargins(20, 16, 20, 16)
        options_layout.setSpacing(12)
        
        opt_title = StrongBodyLabel("Options")
        opt_title.setStyleSheet("font-size: 15px;")
        options_layout.addWidget(opt_title)
        
        # No edition change toggle
        toggle_row = QHBoxLayout()
        toggle_label = BodyLabel("Don't change edition automatically")
        toggle_label.setStyleSheet("color: #aaa;")
        toggle_row.addWidget(toggle_label)
        toggle_row.addStretch()
        
        self._no_edition_switch = SwitchButton(self)
        self._no_edition_switch.setChecked(False)
        toggle_row.addWidget(self._no_edition_switch)
        
        options_layout.addLayout(toggle_row)
        
        desc2 = CaptionLabel("If your current edition doesn't support HWID, the script may change it. Enable this to prevent that.")
        desc2.setWordWrap(True)
        desc2.setStyleSheet("color: #666; font-size: 11px;")
        options_layout.addWidget(desc2)
        
        layout.addWidget(options_card)
        
        # Action Button
        layout.addSpacing(8)
        
        self._activate_btn = PrimaryPushButton("⚡  Activate Windows", self)
        self._activate_btn.setFixedHeight(44)
        self._activate_btn.setStyleSheet("font-size: 15px; font-weight: 600;")
        self._activate_btn.clicked.connect(self._on_activate)
        layout.addWidget(self._activate_btn)
        
        layout.addStretch()
    
    def _on_activate(self):
        """Handle activate button click."""
        params = []
        if self._no_edition_switch.isChecked():
            params.append("/HWID-NoEditionChange")
        else:
            params.append("/HWID")
        
        self.run_script.emit("hwid", params)
