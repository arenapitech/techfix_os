from PySide6.QtWidgets import QWidget,QVBoxLayout,QFormLayout,QComboBox
from servicos.equipamentos import TIPOS
from ui.componentes import botao,tabela,campo,titulo


class PaginaEquipamentos(QWidget):
    def __init__(self,db):
        super().__init__()
        self.db = db
        layout = QVBoxLayout(self)
        layout.addWidget(titulo('Cadastro de equipamentos'))
        form = QFormLayout()
        self.cliente = QComboBox()
        self.tipo = QComboBox()
        
        for chave,nome in TIPOS.items():
            self.tipo.addItem(nome,chave)
        self.marca,self.modelo,self.serie = (campo(45) for _ in range(3))
        
        for rotulo,widget in [
            ('Cliente *',self.cliente),
            ('Tipo *',self.tipo),
            ('Marca',self.marca),('Modelo',self.modelo),
            ('Número de série',self.serie)]:
            
            form.addRow(rotulo,widget)
            
        form.addRow(botao('Salvar equipamento',self.salvar))
        layout.addLayout(form)
        self.tabela = tabela(['ID','Cliente','Tipo','Marca','Modelo','Série'])
        layout.addWidget(self.tabela)
        

        
    def atualizar(self):
        combo_clientes(self.cliente,listar_clientes(self.db))
        preencher(self.tabela,[(i,n,TIPOS[t],m,mo,s) for i,n,t,m,mo,s in listar_equipamentos(self.db)])
        

    def salvar(self):
        try:
            cadastrar_equipamento(self.db,self.cliente.currentData(),self.tipo.currentData(),self.marca.text(),self.modelo.text(),self.serie.text())
            for widget in (self.marca,self.modelo,self.serie):
                widget.clear()
            self.atualizar()
        except Exception as erro:
            aviso(self,erro)

        
        
        
        
        
        
        
        
        
        
        
        
        
        
    #     for chave,nome in TIPOS.items():
    #         self.tipo.addItem(nome,chave)
    #     self.marca,self.modelo,self.serie = (campo(45) for _ in range(3))
        
    #     for rotulo,widget in [('Cliente *',self.cliente),('Tipo *',self.tipo),('Marca',self.marca),('Modelo',self.modelo),('Número de série',self.serie)]:
    #         form.addRow(rotulo,widget)
    #     form.addRow(botao('Salvar equipamento',self.salvar))
    #     layout.addLayout(form)
    #     self.tabela = tabela(['ID','Cliente','Tipo','Marca','Modelo','Série'])
    #     layout.addWidget(self.tabela)

    # def atualizar(self):
    #     combo_clientes(self.cliente,listar_clientes(self.db))
    #     preencher(self.tabela,[(i,n,TIPOS[t],m,mo,s) for i,n,t,m,mo,s in listar_equipamentos(self.db)])

    # def salvar(self):
    #     try:
    #         cadastrar_equipamento(self.db,self.cliente.currentData(),self.tipo.currentData(),self.marca.text(),self.modelo.text(),self.serie.text())
    #         for widget in (self.marca,self.modelo,self.serie):
    #             widget.clear()
    #         self.atualizar()
    #     except Exception as erro:
    #         aviso(self,erro)
