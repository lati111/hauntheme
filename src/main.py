import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from services import navigator

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hauntheme")
        self.resize(800, 600)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)
        self.navigator = navigator.Navigator(self.stack)
        self.navigator.initPages()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
