import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget, QWidget
from PySide6.QtCore import Signal
from windows.home import Ui_HomePage
from windows.play import Ui_PlayPage
from windows.library import Ui_LibraryPage
from windows.download import Ui_DownloadPage


class HomePage(QWidget, Ui_HomePage):
    go_play = Signal()
    go_library = Signal()
    go_download = Signal()

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btn_play.clicked.connect(self.go_play)
        self.btn_library.clicked.connect(self.go_library)
        self.btn_download.clicked.connect(self.go_download)


class PlayPage(QWidget, Ui_PlayPage):
    go_home = Signal()

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btn_back.clicked.connect(self.go_home)


class LibraryPage(QWidget, Ui_LibraryPage):
    go_home = Signal()

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btn_back.clicked.connect(self.go_home)


class DownloadPage(QWidget, Ui_DownloadPage):
    go_home = Signal()

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btn_back.clicked.connect(self.go_home)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HaunTheme")
        self.resize(800, 600)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.home_page = HomePage()
        self.play_page = PlayPage()
        self.library_page = LibraryPage()
        self.download_page = DownloadPage()

        self.stack.addWidget(self.home_page)     # index 0
        self.stack.addWidget(self.play_page)     # index 1
        self.stack.addWidget(self.library_page)  # index 2
        self.stack.addWidget(self.download_page) # index 3

        self.home_page.go_play.connect(lambda: self.stack.setCurrentIndex(1))
        self.home_page.go_library.connect(lambda: self.stack.setCurrentIndex(2))
        self.home_page.go_download.connect(lambda: self.stack.setCurrentIndex(3))

        self.play_page.go_home.connect(lambda: self.stack.setCurrentIndex(0))
        self.library_page.go_home.connect(lambda: self.stack.setCurrentIndex(0))
        self.download_page.go_home.connect(lambda: self.stack.setCurrentIndex(0))


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
