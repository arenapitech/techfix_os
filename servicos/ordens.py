from banco import executar


STATUS = {
    'recebido':'Recebido',
    'em_diagnostico': 'Em diagnósticos',
    'aguardando_aprovacao': 'Aguardando Aprovação',
    'aguardando_peca':'Aguardando Peça',
    'em_reparo':'Em reparo',
    'finalizado': 'Finalizado',
    'cancelado': 'Cancelado'
    }


def abrir_os(db,cliente,equipamento,defeito,usuario,acessorios=''):
    
        
        numero = executar(db, """INSERT INTO ordemservico(idCliente,idEquipamento,defeito_relatado,aberta_por) VALUES (%s, %s, %s, %s,%s)""",(cliente,equipamento,defeito.strip(),acessorios,usuario))
    
