# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'download.ui'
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

class Ui_DownloadPage(object):
    def setupUi(self, DownloadPage):
        if not DownloadPage.objectName():
            DownloadPage.setObjectName(u"DownloadPage")
        DownloadPage.resize(800, 600)
        self.verticalLayout = QVBoxLayout(DownloadPage)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout_top = QHBoxLayout()
        self.horizontalLayout_top.setObjectName(u"horizontalLayout_top")
        self.btn_back = QPushButton(DownloadPage)
        self.btn_back.setObjectName(u"btn_back")
        self.btn_back.setMaximumSize(QSize(80, 30))

        self.horizontalLayout_top.addWidget(self.btn_back)

        self.horizontalSpacer_top = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_top.addItem(self.horizontalSpacer_top)


        self.verticalLayout.addLayout(self.horizontalLayout_top)

        self.verticalSpacer_top = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_top)

        self.label_title = QLabel(DownloadPage)
        self.label_title.setObjectName(u"label_title")
        self.label_title.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.label_title)

        self.label_placeholder = QLabel(DownloadPage)
        self.label_placeholder.setObjectName(u"label_placeholder")
        self.label_placeholder.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.label_placeholder)

        self.verticalSpacer_bottom = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_bottom)


        self.retranslateUi(DownloadPage)

        QMetaObject.connectSlotsByName(DownloadPage)
    # setupUi

    def retranslateUi(self, DownloadPage):
        DownloadPage.setWindowTitle(QCoreApplication.translate("DownloadPage", u"Download", None))
        self.btn_back.setText(QCoreApplication.translate("DownloadPage", u"< Back", None))
        self.label_title.setText(QCoreApplication.translate("DownloadPage", u"Download Page", None))
        self.label_placeholder.setText(QCoreApplication.translate("DownloadPage", u"Placeholder content for the download page.", None))
    # retranslateUi

