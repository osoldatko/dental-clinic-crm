from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_delete_patients(object):
    def setupUi(self, Form_delete_patients):
        Form_delete_patients.setObjectName("Form_delete_patients")
        Form_delete_patients.resize(411, 300)
        self.label = QtWidgets.QLabel(Form_delete_patients)
        self.label.setGeometry(QtCore.QRect(10, 20, 391, 31))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.pushButton = QtWidgets.QPushButton(Form_delete_patients)
        self.pushButton.setGeometry(QtCore.QRect(300, 250, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Form_delete_patients)
        self.pushButton_2.setGeometry(QtCore.QRect(20, 250, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")

        self.retranslateUi(Form_delete_patients)
        QtCore.QMetaObject.connectSlotsByName(Form_delete_patients)

    def retranslateUi(self, Form_delete_patients):
        _translate = QtCore.QCoreApplication.translate
        Form_delete_patients.setWindowTitle(_translate("Form_delete_patients", "Form"))
        self.label.setText(_translate("Form_delete_patients", "Ви впевнені, що хочете видалити картку?"))
        self.pushButton.setText(_translate("Form_delete_patients", "Так"))
        self.pushButton_2.setText(_translate("Form_delete_patients", "Ні"))


class My_delete_patients(QtWidgets.QWidget, Ui_Form_delete_patients):
    def __init__(self, id_patient=None, parent=None):
        super(My_delete_patients, self).__init__(parent)
        self.setupUi(self)
        self.id_patient = id_patient

        self.pushButton.clicked.connect(partial(self.delete_patient, id_patient))
        self.pushButton_2.clicked.connect(self.close)

    def delete_patient(self, id_patient):
        mydb.del_patients(id_patient)
        self.hide()

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()
