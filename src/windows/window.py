from typing import TYPE_CHECKING
from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QPushButton
from PySide6.QtCore import Signal

if TYPE_CHECKING:
    from services.navigator import Navigator

class Window(QWidget):
    go_home = Signal()

    def __init__(self, index: int, navigator: "Navigator"):
        super().__init__()
        self.index = index
        self.navigator = navigator

        self.layout = QVBoxLayout(self)

        self.top_row = QHBoxLayout()
        self.top_row.addStretch()
        self.layout.addLayout(self.top_row)

    def setBacklink(self, index: int):
        self.go_home.connect(lambda: self.navigator.stack.setCurrentIndex(index))
        btn_back = QPushButton("< Back")
        btn_back.setMaximumSize(80, 30)
        btn_back.clicked.connect(self.go_home)
        self.top_row.addWidget(btn_back)
