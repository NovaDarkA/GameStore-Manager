from PyQt6 import QtWidgets, uic
import sys
from LoginController import loginControler
from GestióndeVideojuegosController import GestiVideoGame
from VentasController import ventas
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtGui import QPalette

class LoginDialo(QtWidgets.QMainWindow):
    login_successfull = pyqtSignal()
    def __init__(self, manager):
        super().__init__()
        uic.loadUi("./views/1Login.ui", self)
        self.controllerrs = loginControler(self, manager)
    def apply_theme(self):
        is_dark = self.palette().color(QPalette.ColorRole.Window).lightness()<128

class sell(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./views/2Dashboard.ui", self)
        
class AppManager:
    def __init__(self):
        self.login_window = LoginDialo(self)
        self.sell_window = sell()
        self.login_window.login_successfull.connect(self.show__main__window)
        self.login_window.show() 
    def show__main__window(self):
        self.sell_window.show()
        self.games_controller = GestiVideoGame(self.sell_window, self)
        self.ventas_gamer = ventas(self.sell_window, self)
        self.sell_window.btnLogout.clicked.connect(self.handle_logout)
        self.login_window.close()
    def handle_logout(self):
        self.sell_window.hide()
        self.login_window.show()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    manager = AppManager()
    sys.exit(app.exec())