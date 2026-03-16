from PyQt6 import QtWidgets, uic

class ventas:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.games_window = None
        self.window.btnSales.clicked.connect(self.handle_venta)

    def handle_venta(self):
        if self.games_window is None:
            self.games_window = uic.loadUi("./views/4Ventas.ui")
            self.games_window.btnRegister.clicked.connect(self.regresar_dashboard)
    def regresar_dashboard(self):
        self.window.hide()
        self.games_window.show()