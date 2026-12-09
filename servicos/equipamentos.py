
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
        
    
    
    
