from PyQt6.QtWidgets import QSystemTrayIcon, QMenu, QStyle
from PyQt6.QtGui import QAction
import win32gui
import win32con

class TrayIcon(QSystemTrayIcon):
    def __init__(self, app_instance, wallpaper_app):
        super().__init__()
        self.app_instance = app_instance
        self.wallpaper_app = wallpaper_app
        self.is_paused = False
        standard_icon = self.app_instance.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon)
        self.setIcon(standard_icon)
        self.setToolTip("Video Wallpaper")
        self.menu = QMenu()
        self._build_menu()
        self.setContextMenu(self.menu)

    def _build_menu(self):
        self.pause_action = QAction("Пауза", self)
        self.pause_action.triggered.connect(self._toggle_pause)
        self.menu.addAction(self.pause_action)
        self.menu.addSeparator()
        exit_action = QAction("Выход", self)
        exit_action.triggered.connect(self._on_exit)
        self.menu.addAction(exit_action)

    def _toggle_pause(self):
        self.is_paused = not self.is_paused
        self.wallpaper_app.toggle_pause(self.is_paused)
        self.pause_action.setText("Возобновить" if self.is_paused else "Пауза")

    def _on_exit(self):
        self.hide()
        progman = win32gui.FindWindow("Progman", None)
        win32gui.PostMessage(progman, win32con.WM_COMMAND, 0x1000, 0)
        self.app_instance.quit()