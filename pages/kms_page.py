"""
Online KMS Activation page for MAS GUI.
180-day renewable activation for Windows and Office.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QGridLayout
from PyQt6.QtCore import pyqtSignal

from qfluentwidgets import (
    ScrollArea, SimpleCardWidget, SubtitleLabel, BodyLabel,
    StrongBodyLabel, CaptionLabel, PrimaryPushButton, PushButton,
    SwitchButton, LineEdit, FluentIcon
)


class KMSPage(ScrollArea):
    """Online KMS Activation page."""
    
    run_script = pyqtSignal(str, list)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("kmsPage")
        self.setWidgetResizable(True)
        
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(36, 20, 36, 20)
        layout.setSpacing(16)
        self.setWidget(container)
        
        # Title
        title = SubtitleLabel("Online KMS Activation")
        title.setStyleSheet("font-size: 28px; font-weight: 600;")
        layout.addWidget(title)
        
        caption = CaptionLabel("180-day renewable activation for Windows and Office via KMS servers")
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
            "Online KMS connects to a KMS server to activate Windows and Office for 180 days. "
            "A renewal task can be installed to automatically renew activation, "
            "making it effectively permanent as long as the renewal task is active."
        )
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #aaa; line-height: 1.5;")
        info_layout.addWidget(desc)
        
        details = QHBoxLayout()
        details.setSpacing(24)
        for label, value, color in [
            ("Supported", "Windows / Office", "#58a6ff"),
            ("Period", "180 Days (Renewable)", "#d29922"),
            ("Internet", "Required", "#d29922"),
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
        
        # Options Card
        options_card = SimpleCardWidget(self)
        opt_layout = QVBoxLayout(options_card)
        opt_layout.setContentsMargins(20, 16, 20, 16)
        opt_layout.setSpacing(12)
        
        opt_title = StrongBodyLabel("Options")
        opt_title.setStyleSheet("font-size: 15px;")
        opt_layout.addWidget(opt_title)
        
        # Renewal task toggle
        row1 = QHBoxLayout()
        row1.addWidget(BodyLabel("Install renewal task (auto-renew every 180 days)"))
        row1.addStretch()
        self._renewal_switch = SwitchButton(self)
        self._renewal_switch.setChecked(True)
        row1.addWidget(self._renewal_switch)
        opt_layout.addLayout(row1)
        
        # Edition change toggle
        row2 = QHBoxLayout()
        row2.addWidget(BodyLabel("Change edition if needed for KMS support"))
        row2.addStretch()
        self._edition_switch = SwitchButton(self)
        self._edition_switch.setChecked(True)
        row2.addWidget(self._edition_switch)
        opt_layout.addLayout(row2)
        
        # Custom server
        server_row = QHBoxLayout()
        server_label = CaptionLabel("Custom KMS Server (optional):")
        server_label.setStyleSheet("color: #888;")
        server_row.addWidget(server_label)
        self._server_input = LineEdit(self)
        self._server_input.setPlaceholderText("e.g., kms.example.com")
        self._server_input.setFixedWidth(200)
        server_row.addWidget(self._server_input)
        
        port_label = CaptionLabel("Port:")
        port_label.setStyleSheet("color: #888;")
        server_row.addWidget(port_label)
        self._port_input = LineEdit(self)
        self._port_input.setPlaceholderText("1688")
        self._port_input.setFixedWidth(80)
        server_row.addWidget(self._port_input)
        server_row.addStretch()
        opt_layout.addLayout(server_row)
        
        layout.addWidget(options_card)
        
        # Action Buttons
        layout.addSpacing(8)
        
        actions_label = StrongBodyLabel("Activate")
        actions_label.setStyleSheet("font-size: 16px;")
        layout.addWidget(actions_label)
        
        grid = QGridLayout()
        grid.setSpacing(10)
        
        buttons = [
            ("⚡  Windows", self._activate_windows),
            ("📎  Office (All)", self._activate_office),
            ("📐  Project / Visio", self._activate_projvis),
            ("🔄  Activate All", self._activate_all),
        ]
        
        for i, (label, handler) in enumerate(buttons):
            if i == 3:
                btn = PrimaryPushButton(label, self)
            else:
                btn = PrimaryPushButton(label, self)
            btn.setFixedHeight(40)
            btn.clicked.connect(handler)
            grid.addWidget(btn, 0, i)
        
        layout.addLayout(grid)
        
        # Uninstall
        layout.addSpacing(8)
        self._uninstall_btn = PushButton("Uninstall Online KMS", self)
        self._uninstall_btn.setFixedHeight(36)
        self._uninstall_btn.clicked.connect(self._uninstall)
        layout.addWidget(self._uninstall_btn)
        
        layout.addStretch()
    
    def _build_params(self, base_param):
        """Build parameter list with options."""
        params = [base_param]
        
        if not self._renewal_switch.isChecked():
            params.append("/K-NoRenewalTask")
        
        if not self._edition_switch.isChecked():
            params.append("/K-NoEditionChange")
        
        server = self._server_input.text().strip()
        if server:
            params.append(f"/K-Server-{server}")
        
        port = self._port_input.text().strip()
        if port:
            params.append(f"/K-Port-{port}")
        
        return params
    
    def _activate_windows(self):
        self.run_script.emit("kms", self._build_params("/K-Windows"))
    
    def _activate_office(self):
        self.run_script.emit("kms", self._build_params("/K-Office"))
    
    def _activate_projvis(self):
        self.run_script.emit("kms", self._build_params("/K-ProjectVisio"))
    
    def _activate_all(self):
        self.run_script.emit("kms", self._build_params("/K-WindowsOffice"))
    
    def _uninstall(self):
        self.run_script.emit("kms", ["/K-Uninstall"])
