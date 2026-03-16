from PyQt6 import uic

class GestiVideoGame:
    def __init__(self, manager, window, model):
        self.manager = manager
        self.window = window
        self.model=model
        self.games_window = None
        self.window.btnGames.clicked.connect(self.handle_games)
    
    def handle_games(self):
        if self.games_window is None:
            self.games_window= uic.loadUi("./views/3gestigames.ui")
            self.games_window.btnAdd.clicked.connect(self.regresar_dashboard)
        self.window.hide()
        self.games_window.show()
    
    def regresar_dashboard(self):
        self.games_window.hide()
        self.window.show()