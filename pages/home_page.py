"""
Home/Dashboard page for MAS GUI.
Shows system information and quick action buttons.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QGridLayout
from PyQt6.QtCore import Qt, QThread, pyqtSignal

from qfluentwidgets import (
    ScrollArea, SimpleCardWidget, SubtitleLabel, BodyLabel,
    StrongBodyLabel, CaptionLabel, PrimaryPushButton, PushButton,
    InfoBar, InfoBarPosition, FluentIcon, IconWidget,
    HeaderCardWidget, ProgressRing
)


class SystemInfoWorker(QThread):
    """Background worker to fetch system info without blocking UI."""
    info_ready = pyqtSignal(dict)
    
    def run(self):
        try:
            from utils.system_info import get_all_system_info
            info = get_all_system_info()
        except Exception as e:
            info = {
                "windows_edition": "Error detecting",
                "windows_build": "N/A",
                "windows_activation": "Unknown",
                "office": {"installed": False, "version": "Error", "products": ""},
                "architecture": "N/A",
                "os_version": str(e),
            }
        self.info_ready.emit(info)


class HomePage(ScrollArea):
    """Dashboard page with system info and quick actions."""
    
    # Signal to navigate to a specific page
    navigate_to = pyqtSignal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("homePage")
        self.setWidgetResizable(True)
        
        # Container
        container = QWidget()
        self._layout = QVBoxLayout(container)
        self._layout.setContentsMargins(36, 20, 36, 20)
        self._layout.setSpacing(16)
        self.setWidget(container)
        
        # Title
        title = SubtitleLabel("Dashboard")
        title.setStyleSheet("font-size: 28px; font-weight: 600;")
        self._layout.addWidget(title)
        
        caption = CaptionLabel("System information and quick actions")
        caption.setStyleSheet("color: #888; font-size: 13px;")
        self._layout.addWidget(caption)
        
        self._layout.addSpacing(8)
        
        # System info cards
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(12)
        
        # Windows Info Card
        self._win_card = self._create_info_card(
            FluentIcon.TRANSPARENT, "Windows",
            "Detecting...", "Build: ...", "Status: ..."
        )
        cards_layout.addWidget(self._win_card)
        
        # Office Info Card
        self._office_card = self._create_info_card(
            FluentIcon.DOCUMENT, "Microsoft Office",
            "Detecting...", "", ""
        )
        cards_layout.addWidget(self._office_card)
        
        self._layout.addLayout(cards_layout)
        
        self._layout.addSpacing(8)
        
        # Quick Actions
        actions_title = StrongBodyLabel("Quick Actions")
        actions_title.setStyleSheet("font-size: 16px;")
        self._layout.addWidget(actions_title)
        
        actions_grid = QGridLayout()
        actions_grid.setSpacing(12)
        
        actions = [
            ("⚡  HWID Activation", "Permanent Windows 10/11 activation", "hwid", FluentIcon.SPEED_HIGH),
            ("📎  Ohook Activation", "Permanent Office activation", "ohook", FluentIcon.ATTACH),
            ("🔧  TSforge Activation", "Windows / Office / ESU activation", "tsforge", FluentIcon.DEVELOPER_TOOLS),
            ("🌐  Online KMS", "180-day renewable activation", "kms", FluentIcon.GLOBE),
            ("📊  Check Status", "View current activation status", "status", FluentIcon.MARKET),
            ("🛠️  Troubleshoot", "Fix activation issues", "troubleshoot", FluentIcon.SETTING),
        ]
        
        for i, (label, desc, key, icon) in enumerate(actions):
            btn = self._create_action_card(label, desc, key, icon)
            row = i // 3
            col = i % 3
            actions_grid.addWidget(btn, row, col)
        
        self._layout.addLayout(actions_grid)
        self._layout.addStretch()
        
        # Load system info in background
        self._load_system_info()
    
    def _create_info_card(self, icon, title, line1, line2, line3):
        """Create a system info card."""
        card = SimpleCardWidget(self)
        card.setFixedHeight(160)
        card.setMinimumWidth(280)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(6)
        
        # Header with icon
        header = QHBoxLayout()
        icon_widget = IconWidget(icon, card)
        icon_widget.setFixedSize(20, 20)
        header.addWidget(icon_widget)
        
        title_label = StrongBodyLabel(title)
        title_label.setStyleSheet("font-size: 15px;")
        header.addWidget(title_label)
        header.addStretch()
        layout.addLayout(header)
        
        layout.addSpacing(4)
        
        # Info lines
        l1 = BodyLabel(line1)
        l1.setObjectName("infoLine1")
        layout.addWidget(l1)
        
        l2 = CaptionLabel(line2)
        l2.setObjectName("infoLine2")
        l2.setStyleSheet("color: #888;")
        layout.addWidget(l2)
        
        l3 = CaptionLabel(line3)
        l3.setObjectName("infoLine3")
        l3.setStyleSheet("color: #888;")
        layout.addWidget(l3)
        
        layout.addStretch()
        
        return card
    
    def _create_action_card(self, title, description, key, icon):
        """Create a quick action card button."""
        card = SimpleCardWidget(self)
        card.setFixedHeight(90)
        card.setCursor(Qt.CursorShape.PointingHandCursor)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(4)
        
        header = QHBoxLayout()
        icon_w = IconWidget(icon, card)
        icon_w.setFixedSize(18, 18)
        header.addWidget(icon_w)
        
        title_label = StrongBodyLabel(title)
        title_label.setStyleSheet("font-size: 13px;")
        header.addWidget(title_label)
        header.addStretch()
        layout.addLayout(header)
        
        desc_label = CaptionLabel(description)
        desc_label.setStyleSheet("color: #888; font-size: 11px;")
        layout.addWidget(desc_label)
        layout.addStretch()
        
        # Make the card clickable
        card.mousePressEvent = lambda e: self.navigate_to.emit(key)
        
        return card
    
    def _load_system_info(self):
        """Start background thread to load system info."""
        self._worker = SystemInfoWorker()
        self._worker.info_ready.connect(self._update_system_info)
        self._worker.start()
    
    def _update_system_info(self, info):
        """Update the UI with system information."""
        # Update Windows card
        win_card = self._win_card
        labels = win_card.findChildren(BodyLabel)
        captions = win_card.findChildren(CaptionLabel)
        
        if labels:
            labels[0].setText(info.get("windows_edition", "Unknown"))
        if len(captions) >= 2:
            captions[0].setText(f"Build: {info.get('windows_build', 'N/A')}  |  {info.get('architecture', '')}")
            
            status = info.get("windows_activation", "Unknown")
            captions[1].setText(f"Status: {status}")
            if "Licensed" in status or "Activated" in status:
                captions[1].setStyleSheet("color: #3fb950; font-size: 12px;")
            elif "Unlicensed" in status:
                captions[1].setStyleSheet("color: #f85149; font-size: 12px;")
        
        # Update Office card
        office = info.get("office", {})
        off_labels = self._office_card.findChildren(BodyLabel)
        off_captions = self._office_card.findChildren(CaptionLabel)
        
        if off_labels:
            if office.get("installed"):
                off_labels[0].setText(f"Version: {office.get('version', 'N/A')}")
            else:
                off_labels[0].setText("Not installed")
        
        if off_captions:
            products = office.get("products", "")
            if products:
                off_captions[0].setText(products[:60])
