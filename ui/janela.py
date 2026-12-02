from PySide6.QtWidgets import QTabWidget
from ui.clientes import PaginaClientes

class Janela(QTabWidget):
    def __init__(self, db):
        super().__init__()
        
        
        self.setWindowTitle("TechFix | Ordens de serviço")
        self.resize(1100, 650)
        
        self.addTab(PaginaClientes(db),"Clientes")
        # self.addTab("Nova OS")
        # self.addTab("Ordens de serviço")
        
        self.currentChanged.connect(self.atualizar_pagina)
        self.atualizar_pagina(self.currentIndex())
            
    def atualizar_pagina(self, indice):
        if indice >= 0:
            self.widget(indice).atualizar()
