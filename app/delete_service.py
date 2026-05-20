from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_delete_service(object):
    def setupUi(self, Form_delete_service):
        Form_delete_service.setObjectName("Form_delete_service")
        Form_delete_service.resize(400, 300)
        self.label = QtWidgets.QLabel(Form_delete_service)
        self.label.setGeometry(QtCore.QRect(110, 20, 171, 20))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.pushButton = QtWidgets.QPushButton(Form_delete_service)
        self.pushButton.setGeometry(QtCore.QRect(290, 260, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Form_delete_service)
        self.pushButton_2.setGeometry(QtCore.QRect(10, 260, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")

        self.retranslateUi(Form_delete_service)
        QtCore.QMetaObject.connectSlotsByName(Form_delete_service)

    def retranslateUi(self, Form_delete_service):
        _translate = QtCore.QCoreApplication.translate
        Form_delete_service.setWindowTitle(_translate("Form_delete_service", "Form"))
        self.label.setText(_translate("Form_delete_service", "Видалити послугу?"))
        self.pushButton.setText(_translate("Form_delete_service", "Так"))
        self.pushButton_2.setText(_translate("Form_delete_service", "Ні"))


class My_delete_service(QtWidgets.QWidget, Ui_Form_delete_service):
    def __init__(self, id_service=None, parent=None):
        super(My_delete_service, self).__init__(parent)
        self.setupUi(self)
        self.id_service = id_service

        self.pushButton.clicked.connect(partial(self.delete_service, id_service))
        self.pushButton_2.clicked.connect(self.close)

    def delete_service(self, id_service):
        mydb.del_services(id_service)
        self.hide()

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()
