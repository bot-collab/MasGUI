"""
About page for MAS GUI.
Shows version info, credits, and links.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt, QUrl
from PyQt6.QtGui import QDesktopServices

from qfluentwidgets import (
    ScrollArea, SimpleCardWidget, SubtitleLabel, BodyLabel,
    StrongBodyLabel, CaptionLabel, HyperlinkButton, FluentIcon, PushButton
)


class AboutPage(ScrollArea):
    """About page with version info and links."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("aboutPage")
        self.setWidgetResizable(True)
        
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(36, 20, 36, 20)
        layout.setSpacing(16)
        self.setWidget(container)
        
        title = SubtitleLabel("About")
        title.setStyleSheet("font-size: 28px; font-weight: 600;")
        layout.addWidget(title)
        
        layout.addSpacing(8)
        
        # App Info Card
        app_card = SimpleCardWidget(self)
        app_layout = QVBoxLayout(app_card)
        app_layout.setContentsMargins(24, 20, 24, 20)
        app_layout.setSpacing(8)
        
        app_title = SubtitleLabel("Microsoft Activation Scripts (MAS)")
        app_title.setStyleSheet("font-size: 22px; font-weight: 600;")
        app_layout.addWidget(app_title)
        
        version = StrongBodyLabel("Version 3.11  •  GUI Edition")
        version.setStyleSheet("color: #58a6ff; font-size: 14px;")
        app_layout.addWidget(version)
        
        app_layout.addSpacing(8)
        
        desc = BodyLabel(
            "MAS is an open-source Windows and Office activator featuring "
            "HWID, Ohook, TSforge, KMS38, and Online KMS activation methods. "
            "This GUI provides an intuitive interface for all MAS features "
            "while using the original scripts as the backend."
        )
        desc.setWordWrap(True)
        desc.setStyleSheet("color: #aaa; line-height: 1.6;")
        app_layout.addWidget(desc)
        
        layout.addWidget(app_card)
        
        # Activation Methods Card
        methods_card = SimpleCardWidget(self)
        methods_layout = QVBoxLayout(methods_card)
        methods_layout.setContentsMargins(24, 16, 24, 16)
        methods_layout.setSpacing(6)
        
        methods_title = StrongBodyLabel("Supported Activation Methods")
        methods_title.setStyleSheet("font-size: 15px;")
        methods_layout.addWidget(methods_title)
        
        methods_layout.addSpacing(4)
        
        methods = [
            ("HWID", "Windows 10/11", "Permanent"),
            ("Ohook", "Office", "Permanent"),
            ("TSforge", "Windows / ESU / Office", "Permanent"),
            ("Online KMS", "Windows / Office", "180 Days (Renewable)"),
        ]
        
        for name, product, period in methods:
            row = QHBoxLayout()
            
            name_label = StrongBodyLabel(f"  •  {name}")
            name_label.setFixedWidth(120)
            name_label.setStyleSheet("font-size: 13px;")
            row.addWidget(name_label)
            
            product_label = CaptionLabel(product)
            product_label.setFixedWidth(200)
            product_label.setStyleSheet("color: #888;")
            row.addWidget(product_label)
            
            period_label = CaptionLabel(period)
            if "Permanent" in period:
                period_label.setStyleSheet("color: #3fb950;")
            else:
                period_label.setStyleSheet("color: #d29922;")
            row.addWidget(period_label)
            
            row.addStretch()
            methods_layout.addLayout(row)
        
        layout.addWidget(methods_card)
        
        # Links Card
        links_card = SimpleCardWidget(self)
        links_layout = QVBoxLayout(links_card)
        links_layout.setContentsMargins(24, 16, 24, 16)
        links_layout.setSpacing(8)
        
        links_title = StrongBodyLabel("Links")
        links_title.setStyleSheet("font-size: 15px;")
        links_layout.addWidget(links_title)
        
        links = [
            ("Homepage", "https://massgrave.dev/"),
            ("GitHub Repository", "https://github.com/massgravel/Microsoft-Activation-Scripts"),
            ("Troubleshooting Guide", "https://massgrave.dev/troubleshoot"),
            ("Activation Chart", "https://massgrave.dev/chart"),
        ]
        
        for label, url in links:
            link_btn = HyperlinkButton(url, label, self)
            link_btn.setStyleSheet("font-size: 13px;")
            links_layout.addWidget(link_btn)
        
        layout.addWidget(links_card)
        
        # Credits
        credits_card = SimpleCardWidget(self)
        credits_layout = QVBoxLayout(credits_card)
        credits_layout.setContentsMargins(24, 16, 24, 16)
        credits_layout.setSpacing(4)
        
        credits_title = StrongBodyLabel("Credits")
        credits_title.setStyleSheet("font-size: 15px;")
        credits_layout.addWidget(credits_title)
        
        credits_text = CaptionLabel(
            "MAS scripts by massgravel community\n"
            "GUI built with PyQt6 + PyQt-Fluent-Widgets\n"
            "Fluent Design System by Microsoft"
        )
        credits_text.setStyleSheet("color: #888; line-height: 1.5;")
        credits_layout.addWidget(credits_text)
        
        layout.addWidget(credits_card)
        layout.addStretch()
