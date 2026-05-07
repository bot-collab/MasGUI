"""
Main application window for MAS GUI.
FluentWindow with navigation sidebar and stacked pages.
"""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QSplitter, QStackedWidget
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon

from qfluentwidgets import (
    FluentWindow, NavigationInterface, NavigationItemPosition,
    FluentIcon, setTheme, Theme, setThemeColor, NavigationPushButton,
    SubtitleLabel, isDarkTheme
)

from pages.home_page import HomePage
from pages.hwid_page import HWIDPage
from pages.ohook_page import OhookPage
from pages.tsforge_page import TSforgePage
from pages.kms_page import KMSPage
from pages.status_page import StatusPage
from pages.edition_page import EditionPage
from pages.troubleshoot_page import TroubleshootPage
from pages.about_page import AboutPage
from components.terminal_widget import TerminalWidget
from components.script_runner import ScriptRunner


class MASWindow(FluentWindow):
    """Main MAS GUI application window with Fluent Design."""
    
    def __init__(self):
        super().__init__()
        
        # Window setup
        self.setWindowTitle("MAS — Microsoft Activation Scripts v3.11")
        self.setMinimumSize(1000, 680)
        self.resize(1050, 720)
        
        # Center on screen
        screen = self.screen().availableGeometry()
        self.move(
            (screen.width() - self.width()) // 2,
            (screen.height() - self.height()) // 2
        )
        
        # Set theme
        setTheme(Theme.DARK)
        setThemeColor("#0078d4")
        
        # Script runner
        self._runner = ScriptRunner(self)
        
        # Create central widget with splitter (pages + terminal)
        self._setup_central()
        
        # Create pages
        self._create_pages()
        
        # Setup navigation
        self._setup_navigation()
        
        # Connect signals
        self._connect_signals()
    
    def _setup_central(self):
        """Setup the central widget with a splitter for pages and terminal."""
        # We'll override the stacked widget approach to add terminal at the bottom
        # The FluentWindow already manages stacked widgets via addSubInterface
        pass
    
    def _create_pages(self):
        """Create all page instances."""
        self.home_page = HomePage(self)
        self.hwid_page = HWIDPage(self)
        self.ohook_page = OhookPage(self)
        self.tsforge_page = TSforgePage(self)
        self.kms_page = KMSPage(self)
        self.status_page = StatusPage(self)
        self.edition_page = EditionPage(self)
        self.troubleshoot_page = TroubleshootPage(self)
        self.about_page = AboutPage(self)
        
        # Terminal widget - we'll add it to each page as a shared component
        self.terminal = TerminalWidget(self)
    
    def _setup_navigation(self):
        """Setup the navigation sidebar with all pages."""
        # Main pages
        self.addSubInterface(
            self.home_page, FluentIcon.HOME, "Home"
        )
        
        self.navigationInterface.addSeparator()
        
        self.addSubInterface(
            self.hwid_page, FluentIcon.SPEED_HIGH, "HWID"
        )
        self.addSubInterface(
            self.ohook_page, FluentIcon.ATTACH, "Ohook"
        )
        self.addSubInterface(
            self.tsforge_page, FluentIcon.DEVELOPER_TOOLS, "TSforge"
        )
        self.addSubInterface(
            self.kms_page, FluentIcon.GLOBE, "Online KMS"
        )
        
        self.navigationInterface.addSeparator()
        
        self.addSubInterface(
            self.status_page, FluentIcon.MARKET, "Check Status"
        )
        self.addSubInterface(
            self.edition_page, FluentIcon.SYNC, "Change Edition"
        )
        self.addSubInterface(
            self.troubleshoot_page, FluentIcon.SETTING, "Troubleshoot"
        )
        
        # Bottom items
        self.addSubInterface(
            self.about_page, FluentIcon.INFO, "About",
            position=NavigationItemPosition.BOTTOM
        )
        
        # Set default page
        self.navigationInterface.setDefaultRouteKey(self.home_page.objectName())
    
    def _connect_signals(self):
        """Connect all page signals to the script runner and terminal."""
        # Script runner signals -> terminal
        self._runner.output_received.connect(self.terminal.append_output)
        self._runner.error_received.connect(self.terminal.append_error)
        self._runner.script_started.connect(self._on_script_started)
        self._runner.script_finished.connect(self._on_script_finished)
        
        # Terminal stop button -> runner
        self.terminal.stop_button.clicked.connect(self._runner.stop)
        
        # Page run_script signals -> handler
        self.hwid_page.run_script.connect(self._handle_run_script)
        self.ohook_page.run_script.connect(self._handle_run_script)
        self.tsforge_page.run_script.connect(self._handle_run_script)
        self.kms_page.run_script.connect(self._handle_run_script)
        self.status_page.run_script.connect(self._handle_run_script)
        
        # Interactive scripts
        self.edition_page.run_script.connect(self._handle_run_interactive)
        self.troubleshoot_page.run_script.connect(self._handle_run_interactive)
        
        # Home page navigation
        self.home_page.navigate_to.connect(self._navigate_to_page)
    
    def _handle_run_script(self, script_key, parameters):
        """Handle script execution request from pages."""
        self.terminal.clear()
        self._runner.run_script(script_key, parameters, interactive=False)
    
    def _handle_run_interactive(self, script_key, parameters, interactive):
        """Handle interactive script execution (opens in separate CMD)."""
        self._runner.run_script(script_key, parameters, interactive=True)
    
    def _on_script_started(self, script_name):
        """Handle script start."""
        self.terminal.set_busy(True)
    
    def _on_script_finished(self, exit_code, script_name):
        """Handle script completion."""
        self.terminal.set_busy(False)
    
    def _navigate_to_page(self, page_key):
        """Navigate to a page by key from home page quick actions."""
        page_map = {
            "hwid": self.hwid_page,
            "ohook": self.ohook_page,
            "tsforge": self.tsforge_page,
            "kms": self.kms_page,
            "status": self.status_page,
            "troubleshoot": self.troubleshoot_page,
        }
        
        page = page_map.get(page_key)
        if page:
            self.switchTo(page)
    
    def _init_window(self):
        """Override to customize window initialization."""
        super()._init_window()
        
        # Add terminal at the bottom of the main layout
        # The FluentWindow has a vBoxLayout in its hBoxLayout
        # We need to add terminal to the right side below the stacked widget
        if hasattr(self, 'terminal'):
            # Find the right-side layout and add terminal
            main_layout = self.hBoxLayout
            # The FluentWindow structure:
            # hBoxLayout -> [navigationInterface, right_vbox]
            # right_vbox -> [titleBar, stackedWidget]
            # We add terminal to right_vbox
            if main_layout.count() > 1:
                right_item = main_layout.itemAt(1)
                if right_item and right_item.layout():
                    right_item.layout().addWidget(self.terminal)
