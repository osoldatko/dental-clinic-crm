from PyQt5 import QtCore, QtGui, QtWidgets
from main_window import Main


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    w = Main()
    w.show()
    sys.exit(app.exec_())

