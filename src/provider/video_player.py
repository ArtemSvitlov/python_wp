import os
from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtMultimediaWidgets import QVideoWidget
from PyQt6.QtCore import QUrl, Qt

class VideoPlayerProvider(QMainWindow):
    def __init__(self, video_path: str):
        super().__init__()
        self.video_widget = QVideoWidget()
        self.setCentralWidget(self.video_widget)
        self.media_player = QMediaPlayer()
        self.media_player.setVideoOutput(self.video_widget)
        self.audio_output = QAudioOutput()
        self.audio_output.setMuted(True)
        self.media_player.setAudioOutput(self.audio_output)
        self.media_player.setLoops(QMediaPlayer.Loops.Infinite)
        self.video_path = video_path
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.Tool |
            Qt.WindowType.WindowStaysOnBottomHint
        )

    def create_window(self):
        file_url = QUrl.fromLocalFile(os.path.abspath(self.video_path))
        self.media_player.setSource(file_url)
        self.showFullScreen()
        self.media_player.play()

    def get_hwnd(self) -> int:
        return int(self.winId())

    def set_pause(self, state: bool):
        if state:
            self.media_player.pause()
        else:
            self.media_player.play()