import sys
import os
import signal
from PyQt6.QtWidgets import QApplication
from provider.video_player import VideoPlayerProvider
from system.win_utils import WinUtils
from system.tray import TrayIcon
from core.app import WallpaperApp

def main():
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    qt_app = QApplication(sys.argv)
    qt_app.setQuitOnLastWindowClosed(False)
    video_path = "video.mp4"
    if not os.path.exists(video_path):
        return
    provider = VideoPlayerProvider(video_path)
    sys_utils = WinUtils()
    app = WallpaperApp(provider, sys_utils)
    tray = TrayIcon(qt_app, app)
    tray.show()
    app.start()
    sys.exit(qt_app.exec())

if __name__ == "__main__":
    main()