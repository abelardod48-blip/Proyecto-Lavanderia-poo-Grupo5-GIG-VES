# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'vtn_principal.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QLineEdit,
    QSizePolicy, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(574, 418)
        font = QFont()
        font.setBold(True)
        Dialog.setFont(font)
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(20, 70, 47, 13))
        self.label_2 = QLabel(Dialog)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(20, 140, 47, 13))
        self.label_2.setLineWidth(0)
        self.label_3 = QLabel(Dialog)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(280, 70, 47, 13))
        self.label_4 = QLabel(Dialog)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(250, 30, 81, 16))
        font1 = QFont()
        font1.setPointSize(11)
        self.label_4.setFont(font1)
        self.label_5 = QLabel(Dialog)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(280, 140, 51, 16))
        self.txt_nombre = QLineEdit(Dialog)
        self.txt_nombre.setObjectName(u"txt_nombre")
        self.txt_nombre.setGeometry(QRect(90, 60, 111, 31))
        self.txt_precio = QLineEdit(Dialog)
        self.txt_precio.setObjectName(u"txt_precio")
        self.txt_precio.setGeometry(QRect(90, 130, 111, 31))
        self.txt_tiempo = QLineEdit(Dialog)
        self.txt_tiempo.setObjectName(u"txt_tiempo")
        self.txt_tiempo.setGeometry(QRect(360, 60, 111, 31))
        self.txt_cantidad = QLineEdit(Dialog)
        self.txt_cantidad.setObjectName(u"txt_cantidad")
        self.txt_cantidad.setGeometry(QRect(360, 140, 111, 31))

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Lavander\u00eda", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Nombre ", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"Precio", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"Tiempo", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Producto", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"Cantidad", None))
    # retranslateUi

