"""
Script execution engine for MAS GUI.
Runs .cmd scripts asynchronously and emits output via Qt signals.
"""
import os
import platform
from PyQt6.QtCore import QObject, QProcess, pyqtSignal, pyqtSlot

from utils.paths import get_script_path, get_scripts_dir


class ScriptRunner(QObject):
    """
    Executes .cmd scripts asynchronously using QProcess.
    Emits signals for real-time output streaming to the terminal widget.
    """
    
    output_received = pyqtSignal(str)
    error_received = pyqtSignal(str)
    script_started = pyqtSignal(str)
    script_finished = pyqtSignal(int, str)  # exit_code, script_name
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._process = None
        self._current_script = ""
    
    @property
    def is_running(self):
        """Check if a script is currently running."""
        return self._process is not None and self._process.state() == QProcess.ProcessState.Running
    
    def run_script(self, script_key, parameters=None, interactive=False):
        """
        Run a .cmd script with optional parameters.
        
        Args:
            script_key: Key from SCRIPTS dict (e.g., 'hwid', 'ohook')
            parameters: List of command-line parameters
            interactive: If True, open in a separate CMD window
        """
        if parameters is None:
            parameters = []
        
        if self.is_running:
            self.error_received.emit("⚠ A script is already running. Stop it first.")
            return
        
        script_path = get_script_path(script_key)
        if not script_path:
            self.error_received.emit(f"✗ Script not found: {script_key}")
            return
        
        self._current_script = script_key
        
        if interactive:
            self._run_interactive(script_path, parameters)
        else:
            self._run_captured(script_path, parameters)
    
    def _run_interactive(self, script_path, parameters):
        """Open script in a separate CMD window (for interactive scripts)."""
        self.script_started.emit(os.path.basename(script_path))
        self.output_received.emit(f"▶ Opening {os.path.basename(script_path)} in separate window...")
        
        params = " ".join(parameters)
        cmd = f'start "MAS" cmd.exe /c ""{script_path}" {params}"'
        
        process = QProcess(self)
        process.setWorkingDirectory(get_scripts_dir())
        process.start("cmd.exe", ["/c", cmd])
        
        self.output_received.emit("✓ Script opened in external window.")
        self.script_finished.emit(0, self._current_script)
    
    def _run_captured(self, script_path, parameters):
        """Run script with captured output for terminal display."""
        self._process = QProcess(self)
        self._process.setWorkingDirectory(get_scripts_dir())
        self._process.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
        
        # Connect signals
        self._process.readyReadStandardOutput.connect(self._on_stdout)
        self._process.readyReadStandardError.connect(self._on_stderr)
        self._process.finished.connect(self._on_finished)
        self._process.errorOccurred.connect(self._on_error)
        
        # Build command
        args = ["/c", f'"{script_path}"'] + parameters
        
        self.script_started.emit(os.path.basename(script_path))
        self.output_received.emit(f"▶ Running: {os.path.basename(script_path)} {' '.join(parameters)}")
        self.output_received.emit("─" * 60)
        
        # Set environment to force non-interactive mode for batch scripts
        env = self._process.processEnvironment()
        if env.isEmpty():
            env = QProcess.systemEnvironment()
            proc_env = self._process.processEnvironment()
            for e in env:
                key_val = e.split("=", 1)
                if len(key_val) == 2:
                    proc_env.insert(key_val[0], key_val[1])
            self._process.setProcessEnvironment(proc_env)
        
        self._process.start("cmd.exe", args)
    
    @pyqtSlot()
    def _on_stdout(self):
        """Handle stdout data from the process."""
        if self._process is None:
            return
        data = self._process.readAllStandardOutput().data()
        try:
            text = data.decode('utf-8', errors='replace')
        except Exception:
            text = data.decode('cp437', errors='replace')
        
        for line in text.splitlines():
            stripped = line.rstrip()
            if stripped:
                self.output_received.emit(stripped)
    
    @pyqtSlot()
    def _on_stderr(self):
        """Handle stderr data from the process."""
        if self._process is None:
            return
        data = self._process.readAllStandardError().data()
        try:
            text = data.decode('utf-8', errors='replace')
        except Exception:
            text = data.decode('cp437', errors='replace')
        
        for line in text.splitlines():
            stripped = line.rstrip()
            if stripped:
                self.error_received.emit(stripped)
    
    @pyqtSlot(int)
    def _on_finished(self, exit_code):
        """Handle process completion."""
        self.output_received.emit("─" * 60)
        if exit_code == 0:
            self.output_received.emit("✓ Script completed successfully.")
        else:
            self.output_received.emit(f"✗ Script exited with code: {exit_code}")
        
        self.script_finished.emit(exit_code, self._current_script)
        self._process = None
    
    @pyqtSlot(QProcess.ProcessError)
    def _on_error(self, error):
        """Handle process errors."""
        error_messages = {
            QProcess.ProcessError.FailedToStart: "Failed to start the script. Is cmd.exe available?",
            QProcess.ProcessError.Crashed: "The script crashed.",
            QProcess.ProcessError.Timedout: "The script timed out.",
            QProcess.ProcessError.WriteError: "Write error occurred.",
            QProcess.ProcessError.ReadError: "Read error occurred.",
            QProcess.ProcessError.UnknownError: "An unknown error occurred.",
        }
        msg = error_messages.get(error, "Unknown error")
        self.error_received.emit(f"✗ Error: {msg}")
        self._process = None
    
    def stop(self):
        """Stop the currently running script."""
        if self._process and self._process.state() == QProcess.ProcessState.Running:
            self.output_received.emit("⚠ Stopping script...")
            self._process.kill()
            self._process.waitForFinished(3000)
            self._process = None
            self.output_received.emit("■ Script stopped by user.")
