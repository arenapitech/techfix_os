
from banco import consultar


TIPOS = {
    'celular': 'Celular',
    'notebook':'Notebook',
    'impressora': 'Impressora'
}

def listar_equipamentos(db,cliente=None):
    
    sql = """SELECT e.idEquipamentos, c.nome, e.tipo, e.marca, e.modelo, e.numero_serie FROM equipamentos as e INNER JOINT clientes AS c ON c.idCliente = e.idCliente;"""
    
    if cliente is not None:
        return consultar(db, sql + "WHERE e.idCliente = %s ORDER BY E.idEquipamentos", (cliente,))
    
    return consultar(db, sql + "ORDER BY c.nome, e.idEquipamentos")
        
    
    def cadastrar_equipamento(db,cliente,tipo,marca="",modelo="",serie=""):
        if not cliente or tipo not in  TIPOS:
            raise ValuesError("Selecione cliente e tipo de equipamento.")
        return executar(db,"""INSERT INTO equipamentos(idCliente,tipo,marca,modelo,numero_serie) VALUES(%s, %s, %s, %s, %s )""",(cliente,tipo,opicional(marca,"Marca",45),opicional(modelo,"Modelo",45), opicional(serie,"Numero de Serie ",45)))
    
