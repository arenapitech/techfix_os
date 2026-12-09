from typing import Self

from PySide6.QtWidgets import QLabel, QLineEdit, QMessageBox, QPushButton, QTableWidget,QHeaderView, QAbstractItemView, QTableWidgetItem

def botao(texto, acao, formatacao=None):
    widget = QPushButton(texto)
    widget.clicked.connect(acao)
    

    if formatacao != None:
        widget.setStyleSheet(f"""
            background-color: {formatacao[0]};
            color: {formatacao[1]};
            font-size: {formatacao[2]}px;
            border-radius: {formatacao[3]}px;
        """)
        
    
    return widget

def tabela(colunas):
    widget = QTableWidget(0,len(colunas))
    widget.setHorizontalHeaderLabels(colunas)
    widget.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
    widget.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    widget.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    widget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    return widget

def preencher(widget, linhas):
    widget.clearSelection()
    widget.setCurrentCell(-1,-1)
    widget.setRowCount(len(linhas))
    
    for i, linha in enumerate(linhas):
        for j, valor in enumerate(linha):
            widget.setItem(i,j, QTableWidgetItem("" if valor is None else str(valor)))
            
def campo(limite, dica = ''):
    widget = QLineEdit()
    widget.setMaxLength(limite)
    widget.setPlaceholderText("dica")
    return widget

def titulo(texto):
    widget = QLabel(texto)
    widget.setStyleSheet('font-size: 20px; font-weight: 600;')
    return widget

def aviso(pai, erro):
     QMessageBox.warning(pai, "Atenção", str(erro))

def combo_clientes(widget, clientes):
    selecionado = widget.currentData()
    widget.blockSignals(True)
    try:
        widget.clear()
        widget.addItem('Selecione um cliente',None)
        for numero,nome,telefone,*_ in clientes:
            widget.addItem(f'{nome} · {telefone or "sem telefone"} (#{numero})',numero)
        widget.setCurrentIndex(max(0,widget.findData(selecionado)))
    finally:
        widget.blockSignals(False)
