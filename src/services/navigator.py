from typing import TYPE_CHECKING
from PySide6.QtWidgets import QStackedWidget
from windows import home_window, play_window, library_window, download_window, playlist_window

if TYPE_CHECKING:
    from models.playlist import Playlist

class Navigator:
    def __init__(self, stack: QStackedWidget):
        super().__init__()
        self.stack = stack

    def initPages(self):
        # Create homepage
        self.home_page = home_window.Page(0, self)
        self.stack.addWidget(self.home_page)

        # Create play page
        self.play_page = play_window.Page(1, self)
        self.stack.addWidget(self.play_page)
        self.play_page.setBacklink(self.home_page.index)
        self.home_page.go_play.connect(lambda: self.stack.setCurrentIndex(self.play_page.index)) # home -> play

        # Create library page
        self.library_page = library_window.Page(2, self)
        self.stack.addWidget(self.library_page)
        self.library_page.setBacklink(self.home_page.index)
        self.home_page.go_library.connect(lambda: self.openLibrary()) # home -> library

        # Create library playlist page
        self.playlist_page = playlist_window.Page(3, self)
        self.stack.addWidget(self.playlist_page)
        self.playlist_page.setBacklink(self.library_page.index)

        # Create download page
        self.download_page = download_window.Page(4, self)
        self.stack.addWidget(self.download_page)
        self.download_page.setBacklink(self.home_page.index)
        self.home_page.go_download.connect(lambda: self.stack.setCurrentIndex(self.download_page.index)) # home -> download

    def openLibrary(self):
        self.stack.setCurrentIndex(self.library_page.index)
        self.library_page.init()

    def openLibraryPlaylist(self, playlist: "Playlist"):
        self.stack.setCurrentIndex(self.playlist_page.index)
        self.playlist_page.init(playlist)
