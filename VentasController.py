from PyQt6 import uic

class ventas:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.sales_window = None
        self.window.btnSales.clicked.connect(self.handle_venta)

    def handle_venta(self):
        if self.sales_window is None:
            self.sales_window = uic.loadUi("./views/4ventas.ui")
            self.sales_window.btnAdd.clicked.connect(self.regresar_dashboard)
            self.sales_window.btnRegister.clicked.connect(self.registrar_venta)

        self.window.hide()
        self.sales_window.show()

    def registrar_venta(self):
        print("venta registrada")
    
    def regresar_dashboard(self):
        self.sales_window.hide()
        self.window.show()