from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_change_service(object):
    def setupUi(self, Form_change_service):
        Form_change_service.setObjectName("Form_change_service")
        Form_change_service.resize(400, 300)
        self.label_4 = QtWidgets.QLabel(Form_change_service)
        self.label_4.setGeometry(QtCore.QRect(230, 120, 91, 17))
        self.label_4.setObjectName("label_4")
        self.label = QtWidgets.QLabel(Form_change_service)
        self.label.setGeometry(QtCore.QRect(120, 20, 161, 20))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_6 = QtWidgets.QLabel(Form_change_service)
        self.label_6.setGeometry(QtCore.QRect(350, 140, 31, 17))
        self.label_6.setObjectName("label_6")
        self.label_2 = QtWidgets.QLabel(Form_change_service)
        self.label_2.setGeometry(QtCore.QRect(10, 60, 101, 17))
        self.label_2.setObjectName("label_2")
        self.pushButton = QtWidgets.QPushButton(Form_change_service)
        self.pushButton.setGeometry(QtCore.QRect(300, 270, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.label_5 = QtWidgets.QLabel(Form_change_service)
        self.label_5.setGeometry(QtCore.QRect(170, 140, 31, 17))
        self.label_5.setObjectName("label_5")
        self.spinBox_2 = QtWidgets.QSpinBox(Form_change_service)
        self.spinBox_2.setGeometry(QtCore.QRect(230, 140, 111, 26))
        self.spinBox_2.setMaximum(999)
        self.spinBox_2.setObjectName("spinBox_2")
        self.doubleSpinBox = QtWidgets.QDoubleSpinBox(Form_change_service)
        self.doubleSpinBox.setGeometry(QtCore.QRect(10, 140, 151, 26))
        self.doubleSpinBox.setMaximum(999999.99)
        self.doubleSpinBox.setObjectName("doubleSpinBox")
        self.checkBox = QtWidgets.QCheckBox(Form_change_service)
        self.checkBox.setGeometry(QtCore.QRect(10, 200, 91, 23))
        self.checkBox.setIconSize(QtCore.QSize(16, 16))
        self.checkBox.setObjectName("checkBox")
        self.pushButton_2 = QtWidgets.QPushButton(Form_change_service)
        self.pushButton_2.setGeometry(QtCore.QRect(10, 270, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")
        self.lineEdit = QtWidgets.QLineEdit(Form_change_service)
        self.lineEdit.setGeometry(QtCore.QRect(10, 80, 361, 25))
        self.lineEdit.setObjectName("lineEdit")
        self.label_3 = QtWidgets.QLabel(Form_change_service)
        self.label_3.setGeometry(QtCore.QRect(10, 120, 67, 17))
        self.label_3.setObjectName("label_3")

        self.retranslateUi(Form_change_service)
        QtCore.QMetaObject.connectSlotsByName(Form_change_service)

    def retranslateUi(self, Form_change_service):
        _translate = QtCore.QCoreApplication.translate
        Form_change_service.setWindowTitle(_translate("Form_change_service", "Form"))
        self.label_4.setText(_translate("Form_change_service", "Час послуги"))
        self.label.setText(_translate("Form_change_service", "Введіть нові дані"))
        self.label_6.setText(_translate("Form_change_service", "хв"))
        self.label_2.setText(_translate("Form_change_service", "Назва послуги"))
        self.pushButton.setText(_translate("Form_change_service", "Змінити"))
        self.label_5.setText(_translate("Form_change_service", "грн"))
        self.checkBox.setText(_translate("Form_change_service", "Гарантія"))
        self.pushButton_2.setText(_translate("Form_change_service", "Закрити"))
        self.lineEdit.setText(_translate("Form_change_service", ""))
        self.label_3.setText(_translate("Form_change_service", "Ціна"))


class My_change_services(QtWidgets.QWidget, Ui_Form_change_service):
    def __init__(self, id_service=None, parent=None):
        super(My_change_services, self).__init__(parent)
        self.setupUi(self)
        self.id_service = id_service  # Initialize id_service

        self.pushButton.clicked.connect(partial(self.add_change_service, id_service))
        self.pushButton_2.clicked.connect(self.close)


    def add_change_service(self, id_service):
        service_name = self.lineEdit.text()
        service_price = self.doubleSpinBox.value()
        service_time = self.spinBox_2.value()
        service_guarantee = 0
        if int(self.checkBox.isChecked()) == 1:
            service_guarantee = 1
        mydb.update_services_by_id(service_name, service_price, service_time, service_guarantee, id_service)
        self.hide()

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()
