from PySide6.QtWidgets import QTabWidget
from ui.clientes import PaginaClientes
from ui.equipamentos import PaginaEquipamentos
from ui.nova_os import PaginaNovaOS
from ui.ordens import PaginaOrdens

class Janela(QTabWidget):
    def __init__(self, db, usuario):
        super().__init__()
        
        self.setWindowTitle(f"TechFix | Ordens de serviço • {usuario[1]}")
        self.resize(1100, 650)
        
        self.addTab(PaginaClientes(db),"Clientes")
        self.addTab(PaginaEquipamentos(db),"Equipamento")
        self.addTab(PaginaNovaOS(db,usuario),"Nova OS")
        # self.addTab(PaginaOrdens(db,usuario),"Ordens de serviço")
        
        self.currentChanged.connect(self.atualizar_pagina)
        self.atualizar_pagina(self.currentIndex())
            
    def atualizar_pagina(self, indice):
        if indice >= 0:
            self.widget(indice).atualizar()
