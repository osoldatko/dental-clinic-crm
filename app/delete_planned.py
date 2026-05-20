from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_delete_planned(object):
    def setupUi(self, Form_delete_planned):
        Form_delete_planned.setObjectName("Form_delete_planned")
        Form_delete_planned.resize(400, 300)
        Form_delete_planned.setMinimumSize(QtCore.QSize(400, 300))
        Form_delete_planned.setMaximumSize(QtCore.QSize(400, 300))
        self.label = QtWidgets.QLabel(Form_delete_planned)
        self.label.setGeometry(QtCore.QRect(140, 20, 101, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.pushButton = QtWidgets.QPushButton(Form_delete_planned)
        self.pushButton.setGeometry(QtCore.QRect(300, 260, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Form_delete_planned)
        self.pushButton_2.setGeometry(QtCore.QRect(10, 260, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")

        self.retranslateUi(Form_delete_planned)
        QtCore.QMetaObject.connectSlotsByName(Form_delete_planned)

    def retranslateUi(self, Form_delete_planned):
        _translate = QtCore.QCoreApplication.translate
        Form_delete_planned.setWindowTitle(_translate("Form_delete_planned", "Form"))
        self.label.setText(_translate("Form_delete_planned", "Видалити?"))
        self.pushButton.setText(_translate("Form_delete_planned", "Так"))
        self.pushButton_2.setText(_translate("Form_delete_planned", "Ні"))


class My_delete_planned(QtWidgets.QWidget, Ui_Form_delete_planned):
    def __init__(self, id_planned=None, parent=None):
        super(My_delete_planned, self).__init__(parent)
        self.setupUi(self)
        self.id_planned = id_planned

        self.pushButton.clicked.connect(partial(self.delete_planned, id_planned))
        self.pushButton_2.clicked.connect(self.close)

    def delete_planned(self, id_planned):
        mydb.del_planned_by_id(id_planned)
        self.hide()

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()
