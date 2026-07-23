import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from windows import home, play, library, download

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hauntheme")
        self.resize(800, 600)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.home_page = home.Page()
        self.play_page = play.Page()
        self.library_page = library.Page()
        self.download_page = download.Page()

        self.stack.addWidget(self.home_page)     # index 0
        self.stack.addWidget(self.play_page)     # index 1
        self.stack.addWidget(self.library_page)  # index 2
        self.stack.addWidget(self.download_page) # index 3

        self.home_page.go_play.connect(lambda: self.stack.setCurrentIndex(1))
        self.home_page.go_library.connect(lambda: self.openLibrary())
        self.home_page.go_download.connect(lambda: self.stack.setCurrentIndex(3))

        self.play_page.go_home.connect(lambda: self.stack.setCurrentIndex(0))
        self.library_page.go_home.connect(lambda: self.stack.setCurrentIndex(0))
        self.download_page.go_home.connect(lambda: self.stack.setCurrentIndex(0))

    def openLibrary(self):
        print("opening library page")
        self.stack.setCurrentIndex(2)
        self.library_page.init()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
