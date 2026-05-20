from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_add_appointment(object):
    def setupUi(self, Form_add_appointment):
        Form_add_appointment.setObjectName("Form_add_appointment")
        Form_add_appointment.resize(400, 300)
        self.dateTimeEdit = QtWidgets.QDateTimeEdit(Form_add_appointment)
        self.dateTimeEdit.setGeometry(QtCore.QRect(10, 100, 191, 26))
        self.dateTimeEdit.setObjectName("dateTimeEdit")
        self.label = QtWidgets.QLabel(Form_add_appointment)
        self.label.setGeometry(QtCore.QRect(70, 20, 251, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(Form_add_appointment)
        self.label_2.setGeometry(QtCore.QRect(10, 80, 101, 20))
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(Form_add_appointment)
        self.label_3.setGeometry(QtCore.QRect(10, 160, 51, 17))
        self.label_3.setObjectName("label_3")
        self.comboBox = QtWidgets.QComboBox(Form_add_appointment)
        self.comboBox.setGeometry(QtCore.QRect(10, 180, 331, 25))
        self.comboBox.setObjectName("comboBox")
        self.pushButton = QtWidgets.QPushButton(Form_add_appointment)
        self.pushButton.setGeometry(QtCore.QRect(300, 260, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Form_add_appointment)
        self.pushButton_2.setGeometry(QtCore.QRect(200, 260, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")

        self.retranslateUi(Form_add_appointment)
        QtCore.QMetaObject.connectSlotsByName(Form_add_appointment)

    def retranslateUi(self, Form_add_appointment):
        _translate = QtCore.QCoreApplication.translate
        Form_add_appointment.setWindowTitle(_translate("Form_add_appointment", "Form"))
        self.label.setText(_translate("Form_add_appointment", "Створення нового прийому"))
        self.label_2.setText(_translate("Form_add_appointment", "Дата прийому"))
        self.label_3.setText(_translate("Form_add_appointment", "Лікар"))
        self.pushButton.setText(_translate("Form_add_appointment", "Додати"))
        self.pushButton_2.setText(_translate("Form_add_appointment", "Закрити"))


class My_add_appointment(QtWidgets.QWidget, Ui_Form_add_appointment):
    def __init__(self, id_patient=None, parent=None):
        super(My_add_appointment, self).__init__(parent)
        self.setupUi(self)
        self.id_patient = id_patient

        self.pushButton.clicked.connect(partial(self.add_new_appointment, id_patient))
        self.pushButton_2.clicked.connect(self.close)
        self.show_doctors_combo_box()

    def show_doctors_combo_box(self):
        k = 0
        for i in mydb.select_all_data_doctors():
            self.comboBox.addItem("")
            self.comboBox.setItemText(k, i[1])
            k += 1

    def add_new_appointment(self, id_patient):
        appointment_date = self.dateTimeEdit.dateTime()
        appointment_date_str = appointment_date.toString("yyyy-MM-dd HH:mm:ss")
        appointment_doctor = self.comboBox.currentText()
        id_doctor = mydb.select_data_doctor_by_name(appointment_doctor)[0][0]
        mydb.add_appointments(id_patient, id_doctor, appointment_date_str)
        self.hide()

    window_appointment_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_appointment_hidden.emit()
