from abc import ABC, abstractmethod

class IWallpaper:
    def create_window(self): raise NotImplementedError
    def get_hwnd(self) -> int: raise NotImplementedError
    def set_pause(self, state: bool): raise NotImplementedError



## не трогать тут все норм по дефолту