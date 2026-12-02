from PySide6.QtWidgets import QPushButton, QTableWidget,QHeaderView, QAbstractItemView

def botao(texto, acao):
    widget = QPushButton(texto)
    widget.clicked.connect(acao)
    return widget

def tabela(colunas):
    widget = QTableWidget(0,len(colunas))
    widget.setHorizontalHeaderLabels(colunas)
    widget.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
    widget.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    widget.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    widget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    return widget
