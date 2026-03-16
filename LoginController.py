from PyQt6 import QtWidgets

class loginControler:
    def __init__(self, window, model):
        self.window = window
        self.model = model
        self.window.btnLogin.clicked.connect(self.handle_login)
    
    def handle_login(self):
        
        user = self.window.txtUser.text()
        password = self.window.txtPass.text()
        
        if user == "admin" and password == "123":

            self.window.login_successfull.emit()
            print(user)
        else:
            QtWidgets.QMessageBox.warning(
                self.window,
                "GameStore-Manager - error",
                "login incorrecto"
            )