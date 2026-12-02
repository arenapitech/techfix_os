import os
from contextlib import contextmanager



def conectar():
    import pymysql
    from dotenv import load_dotenv
    
    load_dotenv()
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database="techfix-os",
        charset="utf8mb4",
        autocommit=True
    )

def consultar():
    pass

def executar():
    pass

@contextmanager
def transacao():
    pass
