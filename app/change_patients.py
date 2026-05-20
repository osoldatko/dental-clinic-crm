from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_change_patient(object):
    def setupUi(self, Form_change_patient):
        Form_change_patient.setObjectName("Form_change_patient")
        Form_change_patient.resize(400, 300)
        self.label = QtWidgets.QLabel(Form_change_patient)
        self.label.setGeometry(QtCore.QRect(120, 10, 151, 16))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(Form_change_patient)
        self.label_2.setGeometry(QtCore.QRect(10, 70, 67, 17))
        self.label_2.setObjectName("label_2")
        self.lineEdit = QtWidgets.QLineEdit(Form_change_patient)
        self.lineEdit.setGeometry(QtCore.QRect(10, 100, 351, 25))
        self.lineEdit.setObjectName("lineEdit")
        self.pushButton = QtWidgets.QPushButton(Form_change_patient)
        self.pushButton.setGeometry(QtCore.QRect(318, 260, 71, 25))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Form_change_patient)
        self.pushButton_2.setGeometry(QtCore.QRect(240, 260, 71, 25))
        self.pushButton_2.setObjectName("pushButton_2")
        self.label_3 = QtWidgets.QLabel(Form_change_patient)
        self.label_3.setGeometry(QtCore.QRect(10, 140, 131, 17))
        self.label_3.setObjectName("label_3")
        self.lineEdit_2 = QtWidgets.QLineEdit(Form_change_patient)
        self.lineEdit_2.setGeometry(QtCore.QRect(10, 170, 351, 25))
        self.lineEdit_2.setObjectName("lineEdit_2")

        self.retranslateUi(Form_change_patient)
        QtCore.QMetaObject.connectSlotsByName(Form_change_patient)

    def retranslateUi(self, Form_change_patient):
        _translate = QtCore.QCoreApplication.translate
        Form_change_patient.setWindowTitle(_translate("Form_change_patient", "Form"))
        self.label.setText(_translate("Form_change_patient", "Введіть нові дані"))
        self.label_2.setText(_translate("Form_change_patient", "ПІБ:"))
        self.lineEdit.setText(_translate("Form_change_patient", ""))
        self.pushButton.setText(_translate("Form_change_patient", "Змінити"))
        self.pushButton_2.setText(_translate("Form_change_patient", "Закрити"))
        self.label_3.setText(_translate("Form_change_patient", "Номер телефону:"))
        self.lineEdit_2.setText(_translate("Form_change_patient", ""))


class My_change_patients(QtWidgets.QWidget, Ui_Form_change_patient):
    def __init__(self, id_patient=None, parent=None):
        super(My_change_patients, self).__init__(parent)
        self.setupUi(self)
        self.id_patient = id_patient  # Initialize id_patient

        self.lineEdit.setText(str(mydb.select_data_patients_by_id(id_patient)[0][1]))
        self.lineEdit_2.setText(str(mydb.select_data_patients_by_id(id_patient)[0][2]))
        self.pushButton.clicked.connect(partial(self.add_change_patient, id_patient))
        self.pushButton_2.clicked.connect(self.close)


    def add_change_patient(self, id_patient):
        patient_name = self.lineEdit.text()
        patient_phone = self.lineEdit_2.text()
        mydb.update_patients_by_id(patient_name, patient_phone, id_patient)
        self.hide()

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()
