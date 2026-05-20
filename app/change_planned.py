from PyQt5 import QtCore, QtGui, QtWidgets
from functools import partial
from db_manipulation import mydb


class Ui_Form_change_planned(object):
    def setupUi(self, Form_change_planned):
        Form_change_planned.setObjectName("Form_change_planned")
        Form_change_planned.resize(503, 378)
        Form_change_planned.setMinimumSize(QtCore.QSize(503, 378))
        Form_change_planned.setMaximumSize(QtCore.QSize(503, 378))
        self.timeEdit = QtWidgets.QTimeEdit(Form_change_planned)
        self.timeEdit.setGeometry(QtCore.QRect(20, 260, 118, 26))
        self.timeEdit.setObjectName("timeEdit")
        self.pushButton_2 = QtWidgets.QPushButton(Form_change_planned)
        self.pushButton_2.setGeometry(QtCore.QRect(10, 340, 89, 25))
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton = QtWidgets.QPushButton(Form_change_planned)
        self.pushButton.setGeometry(QtCore.QRect(400, 340, 89, 25))
        self.pushButton.setObjectName("pushButton")
        self.label_3 = QtWidgets.QLabel(Form_change_planned)
        self.label_3.setGeometry(QtCore.QRect(20, 120, 141, 17))
        self.label_3.setObjectName("label_3")
        self.dateTimeEdit = QtWidgets.QDateTimeEdit(Form_change_planned)
        self.dateTimeEdit.setGeometry(QtCore.QRect(20, 200, 194, 26))
        self.dateTimeEdit.setObjectName("dateTimeEdit")
        self.label_5 = QtWidgets.QLabel(Form_change_planned)
        self.label_5.setGeometry(QtCore.QRect(20, 240, 131, 17))
        self.label_5.setObjectName("label_5")
        self.label = QtWidgets.QLabel(Form_change_planned)
        self.label.setGeometry(QtCore.QRect(160, 10, 191, 21))
        font = QtGui.QFont()
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(Form_change_planned)
        self.label_2.setGeometry(QtCore.QRect(20, 50, 67, 17))
        self.label_2.setObjectName("label_2")
        self.lineEdit = QtWidgets.QLineEdit(Form_change_planned)
        self.lineEdit.setGeometry(QtCore.QRect(20, 70, 421, 25))
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit_2 = QtWidgets.QLineEdit(Form_change_planned)
        self.lineEdit_2.setGeometry(QtCore.QRect(20, 140, 281, 25))
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.label_4 = QtWidgets.QLabel(Form_change_planned)
        self.label_4.setGeometry(QtCore.QRect(20, 180, 151, 17))
        self.label_4.setObjectName("label_4")

        self.retranslateUi(Form_change_planned)
        QtCore.QMetaObject.connectSlotsByName(Form_change_planned)

    def retranslateUi(self, Form_change_planned):
        _translate = QtCore.QCoreApplication.translate
        Form_change_planned.setWindowTitle(_translate("Form_change_planned", "Form"))
        self.pushButton_2.setText(_translate("Form_change_planned", "Назад"))
        self.pushButton.setText(_translate("Form_change_planned", "Додати"))
        self.label_3.setText(_translate("Form_change_planned", "Номер телефону:"))
        self.label_5.setText(_translate("Form_change_planned", "Час завершення:"))
        self.label.setText(_translate("Form_change_planned", "Введіть нові дані"))
        self.label_2.setText(_translate("Form_change_planned", "ПІБ:"))
        self.label_4.setText(_translate("Form_change_planned", "Дата та час початку:"))


class My_change_planned(QtWidgets.QWidget, Ui_Form_change_planned):
    def __init__(self, id_planned=None, parent=None):
        super(My_change_planned, self).__init__(parent)
        self.setupUi(self)
        self.id_planned = id_planned

        self.pushButton.clicked.connect(partial(self.add_change_service, id_planned))
        self.pushButton_2.clicked.connect(self.close)


    def add_change_service(self, id_planned):
        patient_name = self.lineEdit.text()
        patient_phone = self.lineEdit_2.text()
        data_start = self.dateTimeEdit.dateTime()
        data_start_time_only = self.dateTimeEdit.time()
        data_start_str = data_start.toString("yyyy-MM-dd HH:mm:ss")
        data_end = self.timeEdit.time()
        data_end_str = data_end.toString("HH:mm:ss")
        if data_start_time_only < data_end:
            mydb.update_planned_by_id(data_start_str, data_end_str, patient_name, patient_phone, id_planned)
            self.hide()
        else:
            self.label.setText("incorrect TIME!!!!!!!!!!!!!")

    window_hidden = QtCore.pyqtSignal()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.window_hidden.emit()
