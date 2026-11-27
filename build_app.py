"""
Builds the program into a double-clickable desktop app.

Usage (put this file in the same folder as bill_calendar.py and the modules folder):
    python build_app.py

Windows -> "Bill Calendar.exe"

Maybe in the future:
    macOS   -> "Bill Calendar.app"
    Linux   -> "Bill Calendar" executable

The finished app is created in the "dist" folder and a copy is placed on your
Desktop.
"""

from pathlib import Path
import ctypes
import os
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
NAME = "Bill Calendar"

"""
    Print and run a shell command from the project's main folder.
"""
def run(cmd):
    print("Running command:", " ".join(str(command) for command in cmd))
    subprocess.check_call(cmd, cwd=HERE)

"""
Find the Windows Desktop, including OneDrive or redirected folders.
"""
def get_desktop_folder():
    if sys.platform != "win32":
        return Path.home() / "Desktop"

    # SHGetFolderPath returns the Desktop location Windows actually uses.
    buffer = ctypes.create_unicode_buffer(260)
    result = ctypes.windll.shell32.SHGetFolderPathW(None, 0x0010, None, 0, buffer)
    if result == 0:
        desktop = Path(buffer.value)
        if desktop.is_dir():
            return desktop

    # Fallback for environments where the shell API cannot resolve the location.
    try:
        import winreg
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders"
        ) as key:
            desktop_value = winreg.QueryValueEx(key, "Desktop")[0]
        desktop = Path(os.path.expandvars(desktop_value))
        if desktop.is_dir():
            return desktop
    except OSError:
        pass

    return None

def main():
    if not (HERE / "bill_calendar.py").exists() or not (HERE / "modules").is_dir():
        sys.exit("Put build_app.py in the same folder as bill_calendar.py and the modules folder, "
                 "then try again.")

    try:
        import PyInstaller
    except ImportError:
        print("Installing PyInstaller (one-time)...")
        run([sys.executable, "-m", "pip", "install", "pyinstaller"])

    print("Building the app...")

    """
        Builds the executable for windows
        Might add functionality for others systems,
        but its not important sisnce this is just for me
    """

    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean",
           "--windowed", "--name", NAME]
    if sys.platform != "darwin":
        cmd.append("--onefile")
    cmd.append("bill_calendar.py")
    
    run(cmd)

    """
        1. Creates new folder in program
        2. Copies the executable to the new folder
        3. Copies the execurable to the desktop
    """

    dist = HERE / "dist"
    if sys.platform == "win32":
        built = dist / f"{NAME}.exe"

    if not built.exists():
        sys.exit(f"Build finished but {built} was not found. Check the messages above.")

    print(f"\nBuilt: {built}")

    desktop = get_desktop_folder()
    if desktop is not None:
        target = desktop / built.name
        try:
            if target.is_dir():
                shutil.rmtree(target)
            if built.is_dir():
                shutil.copytree(built, target, symlinks=True)
            else:
                shutil.copy2(built, target)
            print(f"Copied to your Desktop: {target}")
        except OSError as err:
            print(f"Couldn't copy to Desktop ({err}). You can copy it from the dist folder yourself.")
    else:
        print("Couldn't find your Desktop folder; copy the app from the dist folder yourself.")

if __name__ == "__main__":
    main()