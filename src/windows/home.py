from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Signal
from windows.UI.home import Ui_HomePage

class Page(QWidget, Ui_HomePage):
    go_play = Signal()
    go_library = Signal()
    go_download = Signal()
    
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btn_play.clicked.connect(self.go_play)
        self.btn_library.clicked.connect(self.go_library)
        self.btn_download.clicked.connect(self.go_download)