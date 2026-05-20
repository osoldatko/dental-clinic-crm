from PyQt5 import QtCore, QtGui, QtWidgets
from db_manipulation import mydb


class Ui_Form_add_services(object):
    def setupUi(self, Form_add_services):
        Form_add_services.setObjectName("Form_add_services")
        Form_add_services.resize(400, 300)
        self.label = QtWidgets.QLabel(Form_add_services)
        self.label.setGeometry(QtCore.QRect(90, 10, 231, 20))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_6 = QtWidgets.QLabel(Form_add_services)
        self.label_6.setGeometry(QtCore.QRect(350, 130, 31, 17))
        self.label_6.setObjectName("label_6")
        self.doubleSpinBox = QtWidgets.QDoubleSpinBox(Form_add_services)
        self.doubleSpinBox.setGeometry(QtCore.QRect(10, 130, 151, 26))
        self.doubleSpinBox.setMaximum(999999.99)
        self.doubleSpinBox.setObjectName("doubleSpinBox")
        self.pushButton_2 = QtWidgets.QPushButton(Form_add_services)
        self.pushButton_2.setGeometry(QtCore.QRect(10, 260, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")
        self.label_5 = QtWidgets.QLabel(Form_add_services)
        self.label_5.setGeometry(QtCore.QRect(170, 130, 31, 17))
        self.label_5.setObjectName("label_5")
        self.label_3 = QtWidgets.QLabel(Form_add_services)
        self.label_3.setGeometry(QtCore.QRect(10, 110, 67, 17))
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(Form_add_services)
        self.label_4.setGeometry(QtCore.QRect(230, 110, 91, 17))
        self.label_4.setObjectName("label_4")
        self.spinBox_2 = QtWidgets.QSpinBox(Form_add_services)
        self.spinBox_2.setGeometry(QtCore.QRect(230, 130, 111, 26))
        self.spinBox_2.setMaximum(999)
        self.spinBox_2.setObjectName("spinBox_2")
        self.checkBox = QtWidgets.QCheckBox(Form_add_services)
        self.checkBox.setGeometry(QtCore.QRect(10, 190, 91, 23))
        self.checkBox.setIconSize(QtCore.QSize(16, 16))
        self.checkBox.setObjectName("checkBox")
        self.lineEdit = QtWidgets.QLineEdit(Form_add_services)
        self.lineEdit.setGeometry(QtCore.QRect(10, 70, 361, 25))
        self.lineEdit.setObjectName("lineEdit")
        self.label_2 = QtWidgets.QLabel(Form_add_services)
        self.label_2.setGeometry(QtCore.QRect(10, 50, 101, 17))
        self.label_2.setObjectName("label_2")
        self.pushButton = QtWidgets.QPushButton(Form_add_services)
        self.pushButton.setGeometry(QtCore.QRect(300, 260, 89, 25))
        self.pushButton.setObjectName("pushButton")

        self.retranslateUi(Form_add_services)
        QtCore.QMetaObject.connectSlotsByName(Form_add_services)

    def retranslateUi(self, Form_add_services):
        _translate = QtCore.QCoreApplication.translate
        Form_add_services.setWindowTitle(_translate("Form_add_services", "Form"))
        self.label.setText(_translate("Form_add_services", "Створення нової послуги"))
        self.label_6.setText(_translate("Form_add_services", "хв"))
        self.pushButton_2.setText(_translate("Form_add_services", "Закрити"))
        self.label_5.setText(_translate("Form_add_services", "грн"))
        self.label_3.setText(_translate("Form_add_services", "Ціна"))
        self.label_4.setText(_translate("Form_add_services", "Час послуги"))
        self.checkBox.setText(_translate("Form_add_services", "Гарантія"))
        self.label_2.setText(_translate("Form_add_services", "Назва послуги"))
        self.pushButton.setText(_translate("Form_add_services", "Додати"))


class My_add_services(QtWidgets.QWidget, Ui_Form_add_services):
    def __init__(self, parent=None):
        super(My_add_services, self).__init__(parent)
        self.setupUi(self)

        self.pushButton.clicked.connect(self.add_new_services)
        self.pushButton_2.clicked.connect(self.close)

    def add_new_services(self):
        service_name = self.lineEdit.text()
        service_price = self.doubleSpinBox.value()
        service_time = self.spinBox_2.value()
        service_guarantee = None
        if int(self.checkBox.isChecked()) == 1:
            service_guarantee = 1
        mydb.add_service(service_name, service_price, service_time, service_guarantee)
        self.hide()

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()
