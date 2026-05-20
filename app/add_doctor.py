from PyQt5 import QtCore, QtGui, QtWidgets
from db_manipulation import mydb


class Ui_Form_add_doctor(object):
    def setupUi(self, Form_add_doctor):
        Form_add_doctor.setObjectName("Form_add_doctor")
        Form_add_doctor.resize(400, 300)
        self.pushButton = QtWidgets.QPushButton(Form_add_doctor)
        self.pushButton.setGeometry(QtCore.QRect(318, 260, 71, 25))
        self.pushButton.setObjectName("pushButton")
        self.lineEdit_2 = QtWidgets.QLineEdit(Form_add_doctor)
        self.lineEdit_2.setGeometry(QtCore.QRect(10, 170, 351, 25))
        self.lineEdit_2.setText("")
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.label = QtWidgets.QLabel(Form_add_doctor)
        self.label.setGeometry(QtCore.QRect(120, 10, 151, 16))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_3 = QtWidgets.QLabel(Form_add_doctor)
        self.label_3.setGeometry(QtCore.QRect(10, 140, 131, 17))
        self.label_3.setObjectName("label_3")
        self.label_2 = QtWidgets.QLabel(Form_add_doctor)
        self.label_2.setGeometry(QtCore.QRect(10, 70, 67, 17))
        self.label_2.setObjectName("label_2")
        self.lineEdit = QtWidgets.QLineEdit(Form_add_doctor)
        self.lineEdit.setGeometry(QtCore.QRect(10, 100, 351, 25))
        self.lineEdit.setText("")
        self.lineEdit.setObjectName("lineEdit")
        self.pushButton_2 = QtWidgets.QPushButton(Form_add_doctor)
        self.pushButton_2.setGeometry(QtCore.QRect(240, 260, 71, 25))
        self.pushButton_2.setObjectName("pushButton_2")

        self.retranslateUi(Form_add_doctor)
        QtCore.QMetaObject.connectSlotsByName(Form_add_doctor)

    def retranslateUi(self, Form_add_doctor):
        _translate = QtCore.QCoreApplication.translate
        Form_add_doctor.setWindowTitle(_translate("Form_add_doctor", "Form"))
        self.pushButton.setText(_translate("Form_add_doctor", "Додати"))
        self.label.setText(_translate("Form_add_doctor", "Додавання лікаря"))
        self.label_3.setText(_translate("Form_add_doctor", "Номер телефону:"))
        self.label_2.setText(_translate("Form_add_doctor", "ПІБ:"))
        self.pushButton_2.setText(_translate("Form_add_doctor", "Закрити"))


class My_add_doctor(QtWidgets.QWidget, Ui_Form_add_doctor):
    def __init__(self, parent=None):
        super(My_add_doctor, self).__init__(parent)
        self.setupUi(self)

        self.pushButton.clicked.connect(self.add_new_doctor)
        self.pushButton_2.clicked.connect(self.close)

    def add_new_doctor(self):
        doctor_name = self.lineEdit.text()
        doctor_phone = self.lineEdit_2.text()
        mydb.add_doctor(doctor_name, doctor_phone)
        self.hide()

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()
