import os
import random
import sys
from mp3pleer import Ui_MainWindow
from PyQt5.QtCore import QUrl
from PyQt5.QtMultimedia import QMediaContent, QMediaPlayer
from PyQt5.QtWidgets import QApplication, QFileDialog, QMainWindow

class MusicPlayer(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.player = QMediaPlayer()
        self.player.setVolume(70)
        self.playlist = []
        self.pushButton_5.clicked.connect(
            self.next_track
        )
        self.pushButton.clicked.connect(
            self.rewind_back
        )
        self.pushButton_2.clicked.connect(self.player.play)
        self.pushButton_3.clicked.connect(
            self.player.pause
        )
        self.pushButton_6.clicked.connect(
            self.shuffle_playlist
        )
        self.pushButton_7.clicked.connect(self.open_files)
        self.listWidget.itemDoubleClicked.connect(self.player.setPosition)
        self.player.mediaStatusChanged.connect(self.check_end)
    def open_files(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "Выберите песни","","Audio Files(*.mp3 *wav *.ogg)"
        )
        if files:
            for file in files:
                self.playlist.append(file)
                self.listWidget.addItem(os.path.basename(file))
            if self.player.state() != QMediaPlayer.PlayingState:
                self.play_track(0)

    def play_track(self, index):
        if 0 <= index < len(self.playlist):
            file_path = self.playlist[index]
            self.player.setMedia(QMediaContent(QUrl.fromLocalFile(file_path)))
            self.player.play()
            self.label.setText(os.path.basename(file_path))
            self.listWidget.setCurrentRow(index)
    def play_selected(self):
        self.play_track(self.listWidget.currentRow())
    def next_track(self):
        if not self.playlist:
            return
        next_idx = (self.listWidget.currentRow() + 1)% len(self.playlist)
        self.play_track(next_idx)
    def rewind_back(self):
        new_pos = max(0, self.player.position() - 5000)
        self.player.setPosition(new_pos)
    def rewind_forward(self):
        new_pos = min(0, self.player.position() + 5000)
        self.player.setPosition(new_pos)
    def shuffle_playlist(self):
        if len(self.playlist)>1:
            random.shuffle(self.playlist)
            self.listWidget.clear()
            for file in self.playlist:
                self.listWidget.addItem(os.path.basename(file))
            self.play_track(0)
    def update_slider(self, position):
        self.horizontalSlider.setValue(position)
    def update_duration(self, duration):
        self.horizontalSlider.setRange(0, duration)
    def check_end(self, status):
        if status == QMediaPlayer.EndOfMedia:
            self.next_track()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MusicPlayer()
    window.show()
    sys.exit(app.exec_())        