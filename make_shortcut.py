import os
import sys

try:
    import win32com.client
    def create_shortcut():
        desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
        path = os.path.join(desktop, 'LaundryLink.lnk')
        shell = win32com.client.Dispatch("WScript.Shell")
        shortcut = shell.CreateShortCut(path)
        
        # Paths
        base_dir = os.path.abspath(os.path.dirname(__file__))
        pythonw_path = os.path.join(base_dir, 'venv', 'Scripts', 'pythonw.exe')
        icon_path = os.path.join(base_dir, 'static', 'images', 'favicon.ico') # if exists, otherwise python icon
        if not os.path.exists(icon_path):
            icon_path = pythonw_path
            
        shortcut.Targetpath = pythonw_path
        shortcut.Arguments = "run_desktop.py"
        shortcut.WorkingDirectory = base_dir
        shortcut.IconLocation = icon_path
        shortcut.Save()
        print(f"Successfully created shortcut at {path}")
except ImportError:
    # Use VBScript fallback if win32com is not available
    def create_shortcut():
        vbs_script = """
Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = oWS.SpecialFolders("Desktop") & "\\\\LaundryLink.lnk"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = "{pythonw}"
oLink.Arguments = "run_desktop.py"
oLink.WorkingDirectory = "{base_dir}"
oLink.Description = "LaundryLink Local App"
oLink.IconLocation = "{pythonw}, 0"
oLink.Save
        """
        base_dir = os.path.abspath(os.path.dirname(__file__))
        pythonw = os.path.join(base_dir, 'venv', 'Scripts', 'pythonw.exe')
        
        vbs = vbs_script.format(
            pythonw=pythonw,
            base_dir=base_dir
        )
        
        with open('create_shortcut.vbs', 'w') as f:
            f.write(vbs)
            
        os.system('cscript create_shortcut.vbs')
        os.remove('create_shortcut.vbs')
        print("Successfully created shortcut using VBScript.")

if __name__ == '__main__':
    create_shortcut()
