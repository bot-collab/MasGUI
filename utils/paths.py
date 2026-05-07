"""
Path resolution utilities for MAS GUI.
Resolves paths to the .cmd scripts relative to the GUI directory.
"""
import os
import sys


def get_base_path():
    """Get the base MAS directory (parent of utils/)."""
    if getattr(sys, 'frozen', False):
        # Running as compiled .exe
        return os.path.dirname(sys.executable)
    else:
        # Running as script
        # Paths is in /utils/paths.py, so we go up one level to reach root
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_scripts_dir():
    """Get the Separate-Files-Version directory."""
    return os.path.join(get_base_path(), "Separate-Files-Version")


def get_activators_dir():
    """Get the Activators directory."""
    return os.path.join(get_scripts_dir(), "Activators")


# Script path mapping
SCRIPTS = {
    # Activators
    "hwid": os.path.join("Activators", "HWID_Activation.cmd"),
    "ohook": os.path.join("Activators", "Ohook_Activation_AIO.cmd"),
    "tsforge": os.path.join("Activators", "TSforge_Activation.cmd"),
    "kms": os.path.join("Activators", "Online_KMS_Activation.cmd"),
    # Utilities
    "check_status": "Check_Activation_Status.cmd",
    "change_windows": "Change_Windows_Edition.cmd",
    "change_office": "Change_Office_Edition.cmd",
    "troubleshoot": "Troubleshoot.cmd",
    "extract_oem": "Extract_OEM_Folder.cmd",
}


def get_script_path(script_key):
    """
    Get the full path to a script by its key.
    
    Args:
        script_key: Key from SCRIPTS dict (e.g., 'hwid', 'ohook')
    
    Returns:
        Full absolute path to the script, or None if not found.
    """
    if script_key not in SCRIPTS:
        return None
    
    full_path = os.path.join(get_scripts_dir(), SCRIPTS[script_key])
    
    if os.path.exists(full_path):
        return full_path
    
    return None


def validate_scripts():
    """
    Validate that all expected scripts exist.
    
    Returns:
        dict: {script_key: bool} indicating if each script exists.
    """
    results = {}
    for key in SCRIPTS:
        path = get_script_path(key)
        results[key] = path is not None
    return results
