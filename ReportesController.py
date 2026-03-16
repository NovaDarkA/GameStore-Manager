from PyQt6 import uic

class reportes:
    def __init__(self, window, model):
        self.window=window
        self.model=model
        self.reports_window = None
        self.window.btnReports.clicked.connect(self.handle_reportes)

    def handle_reportes(self) :
        if self.reports_window is None:
            self.reports_window = uic.loadUi("./views/5reportes.ui")
            self.reports_window.btnAdd.clicked.connect(self.regresar_dashboard)

        self.window.hide()
        self.reports_window.show()

    def regresar_dashboard(self):
        self.reports_window.hide()
        self.window.show()