import win32gui
import win32con

class WinUtils:
    def inject_to_desktop(self, hwnd: int):
        progman = win32gui.FindWindow("Progman", None)
        win32gui.SendMessageTimeout(progman, 0x052C, 0, 0, win32con.SMTO_NORMAL, 1000)
        worker_w = 0

        def enum_windows_callback(h, _):
            nonlocal worker_w
            shell_view = win32gui.FindWindowEx(h, 0, "SHELLDLL_DefView", None)
            if shell_view:
                worker_w = win32gui.FindWindowEx(0, h, "WorkerW", None)

        win32gui.EnumWindows(enum_windows_callback, None)

        if worker_w:
            win32gui.SetParent(hwnd, worker_w)