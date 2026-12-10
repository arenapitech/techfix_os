
from banco import consultar, executar
from servicos.validacao import opcional


TIPOS = {
    'celular': 'Celular',
    'notebook':'Notebook',
    'impressora': 'Impressora'
}

def listar_equipamentos(db,cliente=None):
    
    sql = """SELECT e.idEquipamentos, c.nome, e.tipo, e.marca, e.modelo, e.numero_serie FROM equipamentos as e INNER JOIN clientes AS c ON c.idCliente = e.idCliente """
    
    if cliente is not None:
        return consultar(db, sql + "WHERE e.idCliente = %s ORDER BY E.idEquipamentos", (cliente,))
    
    return consultar(db, sql + "ORDER BY c.nome, e.idEquipamentos")
        
        
def cadastrar_equipamento(db, cliente, tipo, marca="", modelo="", serie=""):
    if not cliente or tipo not in TIPOS:
        raise ValueError("Selecione cliente e tipo de equipamento.")
    return executar(db, """INSERT INTO Equipamentos (idCliente,tipo,marca,modelo,numero_serie)
        VALUES (%s,%s,%s,%s,%s)""", (cliente, tipo, opcional(marca,"Marca",45),
        opcional(modelo,"Modelo",45), opcional(serie,"Número de série",45)))
