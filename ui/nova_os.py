from pydoc import text
from tkinter import N
from turtle import width

from PySide6.QtWidgets import QFormLayout, QLineEdit,QWidget, QComboBox,QMessageBox, QLabel
from servicos.ordens import abrir_os
from ui.componentes import aviso, botao,campo,titulo, combo_clientes


class PaginaNovaOS(QWidget):
    def __init__(self,db,usuario):
        super().__init__()
        self.db,self.usuario = db,usuario
        form = QFormLayout(self)
        self.titulo = titulo('Nova ordem de serviço')
        
        form.addRow(self.titulo)
        self.cliente,self.equipamento = QComboBox(),QComboBox()
        self.defeito, self.acessorios = campo(255), campo(255)
        
        form.addRow("Cliente *", self.cliente)
        form.addRow("Equipamento *",self.equipamento)
        form.addRow("Defeito Relatado *", self.defeito)
        form.addRow('Acessórios entregues ', self.acessorios)
        form.addRow('Status inicial', QLabel('Recebido'))
        form.addRow('operador', QLabel(usuario[1]))
        form.addRow(botao("Abrir ordem de serviço", self.salvar))
        
        self.cliente.currentIndexChanged.connect(self.atualizar_equipamentos)
        self.equipamento.currentIndexChanged.connect(self.habilitar)

      
    def atualizar(self):
        combo_clientes(self.cliente,listar_clientes(self.db))
        self.atualizar_equipamentos()

    def habilitar(self):
        self.salvar_botao.setEnabled(self.equipamento.currentData() is not None)

    def atualizar_equipamentos(self):
        anterior = self.equipamento.currentData()
        self.equipamento.clear()
        self.equipamento.addItem('Selecione um equipamento',None)
        cliente = self.cliente.currentData()
        try:
            if cliente is not None:
                for i,_,tipo,marca,modelo,serie in listar_equipamentos(self.db,cliente):
                    self.equipamento.addItem(f'#{i} · {TIPOS[tipo]} {marca or ""} {modelo or ""} ({serie or "sem série"})',i)
            self.equipamento.setCurrentIndex(max(0,self.equipamento.findData(anterior)))
        except Exception as erro:
            aviso(self,erro)
        self.habilitar()

    def salvar(self):
        try:
            numero = abrir_os(self.db,self.cliente.currentData(),self.equipamento.currentData(),self.defeito.text(),self.usuario[0],self.acessorios.text())
            self.defeito.clear()
            self.acessorios.clear()
            QMessageBox.information(self,'TechFix',f'OS #{numero} aberta com sucesso.')
        except Exception as erro:
            aviso(self,erro)
