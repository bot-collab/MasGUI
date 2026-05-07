"""
TSforge Activation page for MAS GUI.
Multi-method activation for Windows, Office, and ESU.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QGridLayout
from PyQt6.QtCore import pyqtSignal, Qt

from qfluentwidgets import (
    ScrollArea, SimpleCardWidget, SubtitleLabel, BodyLabel,
    StrongBodyLabel, CaptionLabel, PrimaryPushButton, PushButton,
    ComboBox, FluentIcon, IconWidget, CardWidget
)


class TSforgePage(ScrollArea):
    """TSforge Activation page with multiple sub-options."""
    
    run_script = pyqtSignal(str, list)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("tsforgePage")
        self.setWidgetResizable(True)
        
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(36, 20, 36, 20)
        layout.setSpacing(16)
        self.setWidget(container)
        
        # Title
        title = SubtitleLabel("TSforge Activation")
        title.setStyleSheet("font-size: 28px; font-weight: 600;")
        layout.addWidget(title)
        
        caption = CaptionLabel("Permanent activation for Windows, Office, and ESU using TSforge")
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
            "TSforge directly patches the Software Protection Platform's data store "
            "to activate Windows, Office, and Extended Security Updates (ESU). "
            "Supports multiple activation methods: StaticCID, ZeroCID, and KMS4k."
        )
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #aaa; line-height: 1.5;")
        info_layout.addWidget(desc)
        
        details = QHBoxLayout()
        details.setSpacing(24)
        for label, value, color in [
            ("Supported", "Windows / Office / ESU", "#58a6ff"),
            ("Period", "Permanent", "#3fb950"),
            ("Internet", "Depends on method", "#d29922"),
        ]:
            dw = QWidget()
            dl = QVBoxLayout(dw)
            dl.setContentsMargins(0, 0, 0, 0)
            dl.setSpacing(2)
            dl.addWidget(CaptionLabel(label))
            val = StrongBodyLabel(value)
            val.setStyleSheet(f"color: {color}; font-size: 13px;")
            dl.addWidget(val)
            details.addWidget(dw)
        details.addStretch()
        info_layout.addLayout(details)
        
        layout.addWidget(info_card)
        
        # Method selector
        method_card = SimpleCardWidget(self)
        method_layout = QHBoxLayout(method_card)
        method_layout.setContentsMargins(20, 12, 20, 12)
        
        method_label = BodyLabel("Activation Method:")
        method_label.setStyleSheet("color: #aaa;")
        method_layout.addWidget(method_label)
        
        self._method_combo = ComboBox(self)
        self._method_combo.addItems(["Auto", "StaticCID", "ZeroCID", "KMS4k"])
        self._method_combo.setCurrentIndex(0)
        self._method_combo.setFixedWidth(160)
        method_layout.addWidget(self._method_combo)
        method_layout.addStretch()
        
        layout.addWidget(method_card)
        
        # Main Action Buttons Grid
        actions_label = StrongBodyLabel("Activate")
        actions_label.setStyleSheet("font-size: 16px;")
        layout.addWidget(actions_label)
        
        grid = QGridLayout()
        grid.setSpacing(10)
        
        buttons = [
            ("⚡  Windows", "/Z-Windows", "Activate Windows OS", True),
            ("📎  Office (All)", "/Z-Office", "Activate all Office apps", True),
            ("📐  Project / Visio", "/Z-ProjectVisio", "Activate Project & Visio only", False),
            ("🛡️  ESU", "/Z-ESU", "Extended Security Updates", False),
            ("🔄  Activate All", "/Z-WindowsESUOffice", "Windows + ESU + Office", True),
        ]
        
        for i, (label, param, tooltip, primary) in enumerate(buttons):
            if primary and i == 4:
                btn = PrimaryPushButton(label, self)
            elif primary:
                btn = PrimaryPushButton(label, self)
            else:
                btn = PushButton(label, self)
            
            btn.setFixedHeight(40)
            btn.setToolTip(tooltip)
            btn.clicked.connect(lambda checked, p=param: self._run(p))
            
            row = i // 3
            col = i % 3
            grid.addWidget(btn, row, col)
        
        layout.addLayout(grid)
        
        # Advanced Options
        layout.addSpacing(8)
        adv_label = StrongBodyLabel("Advanced Options")
        adv_label.setStyleSheet("font-size: 16px;")
        layout.addWidget(adv_label)
        
        adv_card = SimpleCardWidget(self)
        adv_layout = QGridLayout(adv_card)
        adv_layout.setContentsMargins(16, 12, 16, 12)
        adv_layout.setSpacing(8)
        
        adv_buttons = [
            ("KMS Host (Windows)", "/Z-WinHost"),
            ("KMS Host (Office)", "/Z-OffHost"),
            ("APPX Sideloading", "/Z-APPX"),
            ("Reset Rearm/Timers", "/Z-Reset"),
        ]
        
        for i, (label, param) in enumerate(adv_buttons):
            btn = PushButton(label, self)
            btn.setFixedHeight(34)
            btn.clicked.connect(lambda checked, p=param: self._run(p))
            adv_layout.addWidget(btn, i // 2, i % 2)
        
        layout.addWidget(adv_card)
        layout.addStretch()
    
    def _get_method_param(self):
        """Get the method parameter based on combo selection."""
        method = self._method_combo.currentText()
        method_map = {
            "Auto": [],
            "StaticCID": ["/Z-SCID"],
            "ZeroCID": ["/Z-ZCID"],
            "KMS4k": ["/Z-KMS4k"],
        }
        return method_map.get(method, [])
    
    def _run(self, param):
        """Run TSforge with the given parameter."""
        params = [param] + self._get_method_param()
        self.run_script.emit("tsforge", params)
