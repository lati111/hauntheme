from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Signal
from windows.UI.library import Ui_LibraryPage

class Page(QWidget, Ui_LibraryPage):
    go_home = Signal()

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btn_back.clicked.connect(self.go_home)