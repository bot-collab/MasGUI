"""
System information detection for MAS GUI.
Detects Windows edition, build, activation status, and Office info.
"""
import subprocess
import re
import platform


def _run_cmd(command, timeout=10):
    """Run a command and return its output."""
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=timeout,
            shell=True,
            creationflags=0x08000000 if platform.system() == "Windows" else 0  # CREATE_NO_WINDOW
        )
        return result.stdout.strip()
    except Exception:
        return ""


def get_windows_edition():
    """Get the Windows edition name."""
    output = _run_cmd('reg query "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion" /v ProductName')
    match = re.search(r'ProductName\s+REG_SZ\s+(.+)', output)
    if match:
        return match.group(1).strip()
    return "Unknown"


def get_windows_build():
    """Get the Windows build number."""
    output = _run_cmd('reg query "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion" /v CurrentBuildNumber')
    match = re.search(r'CurrentBuildNumber\s+REG_SZ\s+(\d+)', output)
    build = match.group(1) if match else "Unknown"
    
    # Try to get UBR for full build
    output2 = _run_cmd('reg query "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion" /v UBR')
    match2 = re.search(r'UBR\s+REG_DWORD\s+0x([0-9a-fA-F]+)', output2)
    if match2:
        ubr = int(match2.group(1), 16)
        return f"{build}.{ubr}"
    
    return build


def get_windows_activation_status():
    """Get Windows activation status."""
    output = _run_cmd(
        'powershell -NoProfile -Command "'
        "(Get-CimInstance -Query \\\"SELECT LicenseStatus FROM SoftwareLicensingProduct "
        "WHERE ApplicationID='55c92734-d682-4d71-983e-d6ec3f16059f' "
        "AND PartialProductKey IS NOT NULL "
        'AND LicenseDependsOn IS NULL\\").LicenseStatus"',
        timeout=15
    )
    
    status_map = {
        "0": "Unlicensed",
        "1": "Licensed (Activated)",
        "2": "Out-of-Box Grace",
        "3": "Out-of-Tolerance Grace",
        "4": "Non-Genuine Grace",
        "5": "Notification",
        "6": "Extended Grace",
    }
    
    status_code = output.strip()
    return status_map.get(status_code, "Unknown")


def get_office_info():
    """Get installed Office version and edition."""
    # Check Office 16.0 C2R
    for reg_path in [
        r'HKLM\SOFTWARE\Microsoft\Office\ClickToRun\Configuration',
        r'HKLM\SOFTWARE\Wow6432Node\Microsoft\Office\ClickToRun\Configuration',
    ]:
        output = _run_cmd(f'reg query "{reg_path}" /v VersionToReport')
        match = re.search(r'VersionToReport\s+REG_SZ\s+(.+)', output)
        if match:
            version = match.group(1).strip()
            
            # Get product IDs
            output2 = _run_cmd(f'reg query "{reg_path}" /v ProductReleaseIds')
            match2 = re.search(r'ProductReleaseIds\s+REG_SZ\s+(.+)', output2)
            products = match2.group(1).strip() if match2 else "Unknown"
            
            return {
                "installed": True,
                "version": version,
                "products": products,
            }
    
    return {"installed": False, "version": "Not installed", "products": ""}


def get_all_system_info():
    """Get all system information as a dictionary."""
    return {
        "windows_edition": get_windows_edition(),
        "windows_build": get_windows_build(),
        "windows_activation": get_windows_activation_status(),
        "office": get_office_info(),
        "architecture": platform.machine(),
        "os_version": platform.version(),
    }
