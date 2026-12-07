
from banco import consultar


TIPOS = {
    'celular': 'Celular',
    'notebook':'Notebook',
    'impressora': 'Impressora'
}

def listar_equipamentos(db,cliente=None):
    sql = """select e.idEquipamentos, c.nome, e.tipo, e.marca, e.modelo, e.numero_serie from equipamentos as e inner join clientes as c on c.idCliente = e.idCliente;"""
    if cliente is not None:
        return consultar(db, sql + "Where e.idCliente = %s ORDER BY E.idEquipamentos", (cliente,))
    return consultar(db, sql + "ORDER BY c.nome, e.idEquipamentos")
        
    
    
    
