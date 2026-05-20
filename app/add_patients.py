from PyQt5 import QtCore, QtGui, QtWidgets
from db_manipulation import mydb

class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(400, 300)
        self.label = QtWidgets.QLabel(Form)
        self.label.setGeometry(QtCore.QRect(120, 10, 151, 16))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(Form)
        self.label_2.setGeometry(QtCore.QRect(10, 70, 67, 17))
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(Form)
        self.label_3.setGeometry(QtCore.QRect(10, 140, 131, 17))
        self.label_3.setObjectName("label_3")
        self.lineEdit = QtWidgets.QLineEdit(Form)   # patient_name
        self.lineEdit.setGeometry(QtCore.QRect(10, 100, 351, 25))
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit_2 = QtWidgets.QLineEdit(Form)     # patient_phone
        self.lineEdit_2.setGeometry(QtCore.QRect(10, 170, 351, 25))
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.pushButton = QtWidgets.QPushButton(Form)
        self.pushButton.setGeometry(QtCore.QRect(318, 260, 71, 25))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Form)
        self.pushButton_2.setGeometry(QtCore.QRect(240, 260, 71, 25))
        self.pushButton_2.setObjectName("pushButton_2")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.label.setText(_translate("Form", "Додавання пацієнта"))
        self.label_2.setText(_translate("Form", "ПІБ:"))
        self.label_3.setText(_translate("Form", "Номер телефону:"))
        self.lineEdit.setText(_translate("Form", ""))
        self.lineEdit_2.setText(_translate("Form", "+380"))
        self.pushButton.setText(_translate("Form", "Додати"))
        self.pushButton_2.setText(_translate("Form", "Закрити"))
        self.pushButton_2.clicked.connect(self.hide)


class My_add_patients(QtWidgets.QWidget, Ui_Form):
    def __init__(self, parent=None):
        super(My_add_patients, self).__init__(parent)
        self.setupUi(self)

        self.pushButton.clicked.connect(self.add_new_patient)
        self.pushButton_2.clicked.connect(self.close)

    def add_new_patient(self):
        patient_name = self.lineEdit.text()
        patient_phone = self.lineEdit_2.text()
        mydb.add_patients(patient_name, patient_phone)
        self.hide()

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()


