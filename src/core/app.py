class WallpaperApp:
    def __init__(self, provider, sys_utils):
        self.provider = provider
        self.sys_utils = sys_utils

    def start(self):
        self.provider.create_window()
        hwnd = self.provider.get_hwnd()
        self.sys_utils.inject_to_desktop(hwnd)

    def toggle_pause(self, is_paused: bool):
        self.provider.set_pause(is_paused)

    def toggle_pause(self, is_paused: bool):
        self.provider.set_pause(is_paused)