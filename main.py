"""
MAS GUI — Microsoft Activation Scripts v3.11
Entry point for the graphical user interface.

This GUI provides a modern Windows 11 Fluent Design interface
for the MAS .cmd activation scripts.
"""
import sys
import os
import platform

# Add GUI directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    """Main entry point."""
    # Check if running on Windows
    if platform.system() != "Windows":
        print("=" * 50)
        print("  MAS GUI requires Windows to run.")
        print("  The activation scripts are Windows-only.")
        print("=" * 50)
        print("\nThis application can only be used on Windows 10/11.")
        print("You can develop and inspect the code on any OS,")
        print("but execution requires a Windows environment.")
        sys.exit(1)
    
    # Request admin privileges
    from utils.admin import is_admin, run_as_admin
    
    if not is_admin():
        print("Requesting administrator privileges...")
        run_as_admin()
        sys.exit(0)
    
    # Import Qt after admin check to avoid loading UI if we need to re-launch
    from PyQt6.QtWidgets import QApplication
    from PyQt6.QtCore import Qt
    from PyQt6.QtGui import QFont
    
    # High DPI scaling
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    
    app = QApplication(sys.argv)
    app.setApplicationName("MAS GUI")
    app.setApplicationVersion("3.11")
    app.setOrganizationName("massgravel")
    
    # Set default font
    font = QFont("Segoe UI Variable, Segoe UI, Arial", 10)
    app.setFont(font)
    
    # Create and show main window
    from app import MASWindow
    
    window = MASWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
