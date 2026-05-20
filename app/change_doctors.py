from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_change_doctors(object):
    def setupUi(self, Form_change_doctors):
        Form_change_doctors.setObjectName("Form_change_doctors")
        Form_change_doctors.resize(400, 300)
        self.pushButton_2 = QtWidgets.QPushButton(Form_change_doctors)
        self.pushButton_2.setGeometry(QtCore.QRect(240, 260, 71, 25))
        self.pushButton_2.setObjectName("pushButton_2")
        self.lineEdit_2 = QtWidgets.QLineEdit(Form_change_doctors)
        self.lineEdit_2.setGeometry(QtCore.QRect(10, 170, 351, 25))
        self.lineEdit_2.setText("")
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.label_3 = QtWidgets.QLabel(Form_change_doctors)
        self.label_3.setGeometry(QtCore.QRect(10, 140, 131, 17))
        self.label_3.setObjectName("label_3")
        self.label_2 = QtWidgets.QLabel(Form_change_doctors)
        self.label_2.setGeometry(QtCore.QRect(10, 70, 67, 17))
        self.label_2.setObjectName("label_2")
        self.label = QtWidgets.QLabel(Form_change_doctors)
        self.label.setGeometry(QtCore.QRect(120, 10, 151, 16))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.pushButton = QtWidgets.QPushButton(Form_change_doctors)
        self.pushButton.setGeometry(QtCore.QRect(318, 260, 71, 25))
        self.pushButton.setObjectName("pushButton")
        self.lineEdit = QtWidgets.QLineEdit(Form_change_doctors)
        self.lineEdit.setGeometry(QtCore.QRect(10, 100, 351, 25))
        self.lineEdit.setText("")
        self.lineEdit.setObjectName("lineEdit")

        self.retranslateUi(Form_change_doctors)
        QtCore.QMetaObject.connectSlotsByName(Form_change_doctors)

    def retranslateUi(self, Form_change_doctors):
        _translate = QtCore.QCoreApplication.translate
        Form_change_doctors.setWindowTitle(_translate("Form_change_doctors", "Form"))
        self.pushButton_2.setText(_translate("Form_change_doctors", "Закрити"))
        self.label_3.setText(_translate("Form_change_doctors", "Номер телефону:"))
        self.label_2.setText(_translate("Form_change_doctors", "ПІБ:"))
        self.label.setText(_translate("Form_change_doctors", "Введіть нові дані"))
        self.pushButton.setText(_translate("Form_change_doctors", "Змінити"))


class My_change_doctors(QtWidgets.QWidget, Ui_Form_change_doctors):
    def __init__(self, id_doctor=None, parent=None):
        super(My_change_doctors, self).__init__(parent)
        self.setupUi(self)
        self.id_doctor = id_doctor

        self.pushButton.clicked.connect(partial(self.add_change_doctors, id_doctor))
        self.pushButton_2.clicked.connect(self.close)


    def add_change_doctors(self, id_doctor):
        doctor_name = self.lineEdit.text()
        doctor_phone = self.lineEdit_2.text()
        mydb.update_doctors_by_id(doctor_name, doctor_phone, id_doctor)
        self.hide()

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()
