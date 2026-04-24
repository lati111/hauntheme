# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'home.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_HomePage(object):
    def setupUi(self, HomePage):
        if not HomePage.objectName():
            HomePage.setObjectName(u"HomePage")
        HomePage.resize(800, 600)
        self.verticalLayout = QVBoxLayout(HomePage)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer_top = QSpacerItem(20, 80, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_top)

        self.label_title = QLabel(HomePage)
        self.label_title.setObjectName(u"label_title")
        self.label_title.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.label_title)

        self.verticalSpacer_mid = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_mid)

        self.horizontalLayout_play = QHBoxLayout()
        self.horizontalLayout_play.setObjectName(u"horizontalLayout_play")
        self.horizontalSpacer_play_left = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_play.addItem(self.horizontalSpacer_play_left)

        self.btn_play = QPushButton(HomePage)
        self.btn_play.setObjectName(u"btn_play")
        self.btn_play.setMinimumSize(QSize(200, 40))

        self.horizontalLayout_play.addWidget(self.btn_play)

        self.horizontalSpacer_play_right = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_play.addItem(self.horizontalSpacer_play_right)


        self.verticalLayout.addLayout(self.horizontalLayout_play)

        self.horizontalLayout_library = QHBoxLayout()
        self.horizontalLayout_library.setObjectName(u"horizontalLayout_library")
        self.horizontalSpacer_lib_left = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_library.addItem(self.horizontalSpacer_lib_left)

        self.btn_library = QPushButton(HomePage)
        self.btn_library.setObjectName(u"btn_library")
        self.btn_library.setMinimumSize(QSize(200, 40))

        self.horizontalLayout_library.addWidget(self.btn_library)

        self.horizontalSpacer_lib_right = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_library.addItem(self.horizontalSpacer_lib_right)


        self.verticalLayout.addLayout(self.horizontalLayout_library)

        self.horizontalLayout_download = QHBoxLayout()
        self.horizontalLayout_download.setObjectName(u"horizontalLayout_download")
        self.horizontalSpacer_dl_left = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_download.addItem(self.horizontalSpacer_dl_left)

        self.btn_download = QPushButton(HomePage)
        self.btn_download.setObjectName(u"btn_download")
        self.btn_download.setMinimumSize(QSize(200, 40))

        self.horizontalLayout_download.addWidget(self.btn_download)

        self.horizontalSpacer_dl_right = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_download.addItem(self.horizontalSpacer_dl_right)


        self.verticalLayout.addLayout(self.horizontalLayout_download)

        self.verticalSpacer_bottom = QSpacerItem(20, 80, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_bottom)


        self.retranslateUi(HomePage)

        QMetaObject.connectSlotsByName(HomePage)
    # setupUi

    def retranslateUi(self, HomePage):
        HomePage.setWindowTitle(QCoreApplication.translate("HomePage", u"Home", None))
        self.label_title.setText(QCoreApplication.translate("HomePage", u"Home", None))
        self.btn_play.setText(QCoreApplication.translate("HomePage", u"Play", None))
        self.btn_library.setText(QCoreApplication.translate("HomePage", u"Library", None))
        self.btn_download.setText(QCoreApplication.translate("HomePage", u"Download", None))
    # retranslateUi

