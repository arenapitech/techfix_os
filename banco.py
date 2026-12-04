import os
from contextlib import closing, contextmanager



def conectar():
    import pymysql
    from dotenv import load_dotenv
    
    load_dotenv()
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_BANCO"],
        charset="utf8mb4", autocommit=True
    )

def consultar(db, sql, dados=()):
    with closing(db.cursor()) as cursor:
        cursor.execute(sql, dados)
        return cursor.fetchall()

def executar(db, sql, dados=()):
    with closing(db.cursor()) as cursor:
        cursor.execute(sql, dados)
        return cursor.lastrowid

@contextmanager
def transacao(db):
    db.begin()          # 1. ANTES: roda ao entrar no 'with'
    try:
        yield           # 2. PAUSA: entrega o controle para o seu código dentro do 'with'
        db.commit()     # 3. DEPOIS (sucesso): roda quando o bloco 'with' termina sem erros
    except Exception:
        db.rollback()   # 3. DEPOIS (erro): roda se alguma query dentro do 'with' falhar
        raise
