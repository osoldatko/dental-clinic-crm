from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_change_appointmet(object):
    def setupUi(self, Form_change_appointmet):
        Form_change_appointmet.setObjectName("Form_change_appointmet")
        Form_change_appointmet.resize(400, 300)
        self.pushButton_2 = QtWidgets.QPushButton(Form_change_appointmet)
        self.pushButton_2.setGeometry(QtCore.QRect(200, 260, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")
        self.label = QtWidgets.QLabel(Form_change_appointmet)
        self.label.setGeometry(QtCore.QRect(120, 10, 161, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(Form_change_appointmet)
        self.label_2.setGeometry(QtCore.QRect(10, 50, 101, 20))
        self.label_2.setObjectName("label_2")
        self.pushButton = QtWidgets.QPushButton(Form_change_appointmet)
        self.pushButton.setGeometry(QtCore.QRect(300, 260, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.dateTimeEdit = QtWidgets.QDateTimeEdit(Form_change_appointmet)
        self.dateTimeEdit.setGeometry(QtCore.QRect(10, 70, 191, 26))
        self.dateTimeEdit.setObjectName("dateTimeEdit")
        self.comboBox = QtWidgets.QComboBox(Form_change_appointmet)
        self.comboBox.setGeometry(QtCore.QRect(10, 140, 331, 25))
        self.comboBox.setObjectName("comboBox")
        self.label_3 = QtWidgets.QLabel(Form_change_appointmet)
        self.label_3.setGeometry(QtCore.QRect(10, 120, 51, 17))
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(Form_change_appointmet)
        self.label_4.setGeometry(QtCore.QRect(10, 190, 151, 17))
        self.label_4.setObjectName("label_4")
        self.doubleSpinBox = QtWidgets.QDoubleSpinBox(Form_change_appointmet)
        self.doubleSpinBox.setGeometry(QtCore.QRect(10, 210, 191, 26))
        self.doubleSpinBox.setMaximum(99999.99)
        self.doubleSpinBox.setObjectName("doubleSpinBox")

        self.retranslateUi(Form_change_appointmet)
        QtCore.QMetaObject.connectSlotsByName(Form_change_appointmet)

    def retranslateUi(self, Form_change_appointmet):
        _translate = QtCore.QCoreApplication.translate
        Form_change_appointmet.setWindowTitle(_translate("Form_change_appointmet", "Form"))
        self.pushButton_2.setText(_translate("Form_change_appointmet", "Закрити"))
        self.label.setText(_translate("Form_change_appointmet", "Введіть нові дані"))
        self.label_2.setText(_translate("Form_change_appointmet", "Дата прийому"))
        self.pushButton.setText(_translate("Form_change_appointmet", "Змінити"))
        self.label_3.setText(_translate("Form_change_appointmet", "Лікар"))
        self.label_4.setText(_translate("Form_change_appointmet", "Загальна ціна послуг"))


class My_change_appointment(QtWidgets.QWidget, Ui_Form_change_appointmet):
    def __init__(self, id_appointment=None, parent=None):
        super(My_change_appointment, self).__init__(parent)
        self.setupUi(self)
        self.id_appointment = id_appointment

        self.pushButton.clicked.connect(partial(self.change_appointments, id_appointment))
        self.pushButton_2.clicked.connect(self.close)
        self.show_doctors_combo_box()

    def show_doctors_combo_box(self):
        k = 0
        for i in mydb.select_all_data_doctors():
            self.comboBox.addItem("")
            self.comboBox.setItemText(k, i[1])
            k += 1

    def change_appointments(self, id_appointment):
        appointment_date = self.dateTimeEdit.dateTime()
        appointment_date_str = appointment_date.toString("yyyy-MM-dd HH:mm:ss")     # datetime
        appointment_doctor = self.comboBox.currentText()
        id_doctor = mydb.select_data_doctor_by_name(appointment_doctor)[0][0]       # id_doctor
        money = self.doubleSpinBox.value()
        mydb.update_change_by_id(id_doctor, appointment_date_str, money, id_appointment)
        self.hide()

    window_appointment_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_appointment_hidden.emit()
