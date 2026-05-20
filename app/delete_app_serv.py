from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_del_app_serv(object):
    def setupUi(self, Form_del_app_serv):
        Form_del_app_serv.setObjectName("Form_del_app_serv")
        Form_del_app_serv.resize(400, 300)
        self.label = QtWidgets.QLabel(Form_del_app_serv)
        self.label.setGeometry(QtCore.QRect(150, 10, 101, 41))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.pushButton = QtWidgets.QPushButton(Form_del_app_serv)
        self.pushButton.setGeometry(QtCore.QRect(290, 260, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Form_del_app_serv)
        self.pushButton_2.setGeometry(QtCore.QRect(10, 260, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")

        self.retranslateUi(Form_del_app_serv)
        QtCore.QMetaObject.connectSlotsByName(Form_del_app_serv)

    def retranslateUi(self, Form_del_app_serv):
        _translate = QtCore.QCoreApplication.translate
        Form_del_app_serv.setWindowTitle(_translate("Form_del_app_serv", "Form"))
        self.label.setText(_translate("Form_del_app_serv", "Видалити?"))
        self.pushButton.setText(_translate("Form_del_app_serv", "Так"))
        self.pushButton_2.setText(_translate("Form_del_app_serv", "Ні"))


class My_delete_app_serv(QtWidgets.QWidget, Ui_Form_del_app_serv):
    def __init__(self, id_app_serv=None, parent=None):
        super(My_delete_app_serv, self).__init__(parent)
        self.setupUi(self)
        self.id_app_serv = id_app_serv

        self.pushButton.clicked.connect(partial(self.delete_app_serv, id_app_serv))
        self.pushButton_2.clicked.connect(self.close)

    def delete_app_serv(self, id_app_serv):
        id_appointment = mydb.select_data_appointment_services_by_id(id_app_serv)[0][1]
        mydb.del_appointment_services(id_app_serv)
        appointment_money = 0
        for i in mydb.select_data_appointment_services_by_id_appointment(id_appointment):
            appointment_money += mydb.select_data_services_by_id(i[2])[0][2]
        mydb.update_appointment_by_id(appointment_money, id_appointment)
        self.hide()

    window_appointment_services_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_appointment_services_hidden.emit()
