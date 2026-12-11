from PySide6.QtWidgets import QDialog,QFormLayout,QLineEdit
from servicos.usuarios import autenticar
from ui.componentes import botao,campo,titulo,aviso


class Login(QDialog):
    def __init__(self,db):
        super().__init__()
        self.db,self.usuario = db,None
        self.setWindowTitle('TechFix | Acesso')
        self.setMinimumWidth(360)
        form = QFormLayout(self)
        form.addRow(titulo('Acesso do operador'))
        self.login,self.senha = campo(30),campo(256)
        self.senha.setEchoMode(QLineEdit.EchoMode.Password)
        form.addRow('Login',self.login)
        form.addRow('Senha',self.senha)
        entrar = botao('Entrar',self.entrar)
        entrar.setDefault(True)
        form.addRow(entrar)
        form.addRow(botao('Cancelar',self.reject))

    def entrar(self):
        try:
            self.usuario = autenticar(self.db,self.login.text(),self.senha.text())
            self.senha.clear()
            self.accept()
        except Exception as erro:
            self.senha.clear()
            aviso(self,erro)
