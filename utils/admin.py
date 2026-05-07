"""
UAC (User Account Control) elevation utilities for MAS GUI.
Ensures the application runs with administrator privileges.
"""
import sys
import os
import platform


def is_admin():
    """Check if the current process has administrator privileges."""
    if platform.system() != "Windows":
        return False
    
    try:
        import ctypes
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except Exception:
        return False


def run_as_admin():
    """
    Re-launch the current script with administrator privileges.
    Returns True if elevation was requested, False if already admin.
    """
    if is_admin():
        return False
    
    if platform.system() != "Windows":
        return False
    
    try:
        import ctypes
        
        if getattr(sys, 'frozen', False):
            # Running as compiled .exe
            executable = sys.executable
            params = ""
        else:
            # Running as script
            executable = sys.executable
            params = f'"{os.path.abspath(sys.argv[0])}"'
            if len(sys.argv) > 1:
                params += " " + " ".join(f'"{arg}"' for arg in sys.argv[1:])
        
        # ShellExecuteW with 'runas' verb to trigger UAC
        ret = ctypes.windll.shell32.ShellExecuteW(
            None,           # hwnd
            "runas",        # lpOperation
            executable,     # lpFile
            params,         # lpParameters
            None,           # lpDirectory
            1               # nShowCmd (SW_SHOWNORMAL)
        )
        
        # Return value > 32 means success
        if ret > 32:
            sys.exit(0)
        
        return False
        
    except Exception:
        return False
