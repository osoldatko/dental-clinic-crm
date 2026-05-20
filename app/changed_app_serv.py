from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_change_app_serv(object):
    def setupUi(self, Form_change_app_serv):
        Form_change_app_serv.setObjectName("Form_change_app_serv")
        Form_change_app_serv.resize(400, 300)
        self.label_6 = QtWidgets.QLabel(Form_change_app_serv)
        self.label_6.setGeometry(QtCore.QRect(10, 70, 101, 17))
        self.label_6.setObjectName("label_6")
        self.label = QtWidgets.QLabel(Form_change_app_serv)
        self.label.setGeometry(QtCore.QRect(110, 10, 161, 31))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.pushButton = QtWidgets.QPushButton(Form_change_app_serv)
        self.pushButton.setGeometry(QtCore.QRect(300, 260, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Form_change_app_serv)
        self.pushButton_2.setGeometry(QtCore.QRect(10, 260, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")
        self.label_2 = QtWidgets.QLabel(Form_change_app_serv)
        self.label_2.setGeometry(QtCore.QRect(10, 160, 181, 17))
        self.label_2.setObjectName("label_2")
        self.comboBox = QtWidgets.QComboBox(Form_change_app_serv)
        self.comboBox.setGeometry(QtCore.QRect(10, 90, 86, 25))
        self.comboBox.setObjectName("comboBox")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")

        self.retranslateUi(Form_change_app_serv)
        QtCore.QMetaObject.connectSlotsByName(Form_change_app_serv)

    def retranslateUi(self, Form_change_app_serv):
        _translate = QtCore.QCoreApplication.translate
        Form_change_app_serv.setWindowTitle(_translate("Form_change_app_serv", "Form"))
        self.label_6.setText(_translate("Form_change_app_serv", "Номер зубу:"))
        self.label.setText(_translate("Form_change_app_serv", "Введіть нові дані"))
        self.pushButton.setText(_translate("Form_change_app_serv", "Змінити"))
        self.pushButton_2.setText(_translate("Form_change_app_serv", "Закрити"))
        self.label_2.setText(_translate("Form_change_app_serv", "Дата закінчення гарантії:"))
        self.comboBox.setItemText(0, _translate("Form_change_app_serv", "0"))
        self.comboBox.setItemText(1, _translate("Form_change_app_serv", "11"))
        self.comboBox.setItemText(2, _translate("Form_change_app_serv", "12"))
        self.comboBox.setItemText(3, _translate("Form_change_app_serv", "13"))
        self.comboBox.setItemText(4, _translate("Form_change_app_serv", "14"))
        self.comboBox.setItemText(5, _translate("Form_change_app_serv", "15"))
        self.comboBox.setItemText(6, _translate("Form_change_app_serv", "16"))
        self.comboBox.setItemText(7, _translate("Form_change_app_serv", "17"))
        self.comboBox.setItemText(8, _translate("Form_change_app_serv", "18"))
        self.comboBox.setItemText(9, _translate("Form_change_app_serv", "21"))
        self.comboBox.setItemText(10, _translate("Form_change_app_serv", "22"))
        self.comboBox.setItemText(11, _translate("Form_change_app_serv", "23"))
        self.comboBox.setItemText(12, _translate("Form_change_app_serv", "24"))
        self.comboBox.setItemText(13, _translate("Form_change_app_serv", "25"))
        self.comboBox.setItemText(14, _translate("Form_change_app_serv", "26"))
        self.comboBox.setItemText(15, _translate("Form_change_app_serv", "27"))
        self.comboBox.setItemText(16, _translate("Form_change_app_serv", "28"))
        self.comboBox.setItemText(17, _translate("Form_change_app_serv", "31"))
        self.comboBox.setItemText(18, _translate("Form_change_app_serv", "32"))
        self.comboBox.setItemText(19, _translate("Form_change_app_serv", "33"))
        self.comboBox.setItemText(20, _translate("Form_change_app_serv", "34"))
        self.comboBox.setItemText(21, _translate("Form_change_app_serv", "35"))
        self.comboBox.setItemText(22, _translate("Form_change_app_serv", "36"))
        self.comboBox.setItemText(23, _translate("Form_change_app_serv", "37"))
        self.comboBox.setItemText(24, _translate("Form_change_app_serv", "38"))
        self.comboBox.setItemText(25, _translate("Form_change_app_serv", "41"))
        self.comboBox.setItemText(26, _translate("Form_change_app_serv", "42"))
        self.comboBox.setItemText(27, _translate("Form_change_app_serv", "43"))
        self.comboBox.setItemText(28, _translate("Form_change_app_serv", "44"))
        self.comboBox.setItemText(29, _translate("Form_change_app_serv", "45"))
        self.comboBox.setItemText(30, _translate("Form_change_app_serv", "46"))
        self.comboBox.setItemText(31, _translate("Form_change_app_serv", "47"))
        self.comboBox.setItemText(32, _translate("Form_change_app_serv", "48"))


class My_change_app_serv(QtWidgets.QWidget, Ui_Form_change_app_serv):
    date_end_str = None
    def __init__(self, id_app_serv=None, parent=None):
        super(My_change_app_serv, self).__init__(parent)
        self.setupUi(self)
        self.id_app_serv = id_app_serv

        self.date_end_str = None
        self.pushButton.clicked.connect(partial(self.changed_app_serv, id_app_serv))
        self.pushButton_2.clicked.connect(self.close)
        if mydb.select_data_appointment_services_by_id(id_app_serv)[0][4] is not None:
            self.dateTimeEdit = QtWidgets.QDateTimeEdit(self)
            self.dateTimeEdit.setGeometry(QtCore.QRect(10, 180, 194, 26))
            self.date_end_str = 1
        else:
            self.label_2.setText("")


    def changed_app_serv(self, id_app_serv):
        if self.date_end_str is not None:
            date_end = self.dateTimeEdit.dateTime()
            self.date_end_str = date_end.toString("yyyy-MM-dd HH:mm:ss")
        teeth_numbers = int(self.comboBox.currentText())
        mydb.update_appointment_services_by_id(id_app_serv, teeth_numbers, self.date_end_str)
        self.hide()

    window_appointment_services_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_appointment_services_hidden.emit()
