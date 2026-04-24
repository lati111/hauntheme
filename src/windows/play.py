from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Signal
from windows.UI.play import Ui_PlayPage

class Page(QWidget, Ui_PlayPage):
    go_home = Signal()

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btn_back.clicked.connect(self.go_home)