from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_delete_appointment(object):
    def setupUi(self, Form_delete_appointment):
        Form_delete_appointment.setObjectName("Form_delete_appointment")
        Form_delete_appointment.resize(394, 199)
        self.label = QtWidgets.QLabel(Form_delete_appointment)
        self.label.setGeometry(QtCore.QRect(130, 10, 121, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.pushButton = QtWidgets.QPushButton(Form_delete_appointment)
        self.pushButton.setGeometry(QtCore.QRect(290, 160, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Form_delete_appointment)
        self.pushButton_2.setGeometry(QtCore.QRect(10, 160, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")

        self.retranslateUi(Form_delete_appointment)
        QtCore.QMetaObject.connectSlotsByName(Form_delete_appointment)

    def retranslateUi(self, Form_delete_appointment):
        _translate = QtCore.QCoreApplication.translate
        Form_delete_appointment.setWindowTitle(_translate("Form_delete_appointment", "Form"))
        self.label.setText(_translate("Form_delete_appointment", "Ви впевнені?"))
        self.pushButton.setText(_translate("Form_delete_appointment", "Так"))
        self.pushButton_2.setText(_translate("Form_delete_appointment", "Ні"))


class My_delete_appointment(QtWidgets.QWidget, Ui_Form_delete_appointment):
    def __init__(self, id_appointment=None, parent=None):
        super(My_delete_appointment, self).__init__(parent)
        self.setupUi(self)
        self.id_appointment = id_appointment

        self.pushButton.clicked.connect(partial(self.delete_appointments, id_appointment))
        self.pushButton_2.clicked.connect(self.close)

    def delete_appointments(self, id_appointment):
        mydb.del_appointment(id_appointment)
        self.hide()

    window_appointment_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_appointment_hidden.emit()
