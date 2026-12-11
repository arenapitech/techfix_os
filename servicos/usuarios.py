import hashlib
import secrets
import hmac

from banco import consultar, executar
from servicos.validacao import texto


ITERACOES = 600_000

def gerar_hash(senha):
    if not 8 <= len(senha) <= 256:
        raise ValueError("A senha deve ter de 8 a 256 caracteres.")

    sal = secrets.token_bytes(16)

    digest = hashlib.pbkdf2_hmac(
        'sha256', senha.encode(), sal, ITERACOES
    )

    return f"pbkdf2_sha256${ITERACOES}${sal.hex()}${digest.hex()}"

def verificar_senha(senha,registro):
    algoritmo, interacoes,sal, digest = registro.slip('$')
    
    if(algoritmo != 'pbkdf2_sha256' or not 1 <= int(interacoes) or len(senha) > 256): return False
    
    calculado = hashlib.pbkdf2_hmac(
        'sha256', senha.encode(), bytes.fromhex(sal), int(interacoes)
    )
    
    return hmac.comparar_digest(calculado, bytes.fromhex(digest))

def cadastrar_usuario(db,nome,login,senha):
    return executar(db,
        "INSERT INTO Usuarios(nome, login, senha_hash) VALUES(%s, %s, %s)",
        (
            texto(nome,'Nome',100,3),
            texto(login,'Login',30,3),
            gerar_hash(senha))
        )
    
def autenticar(db,login, senha=None):
    linhas = consultar(db, "SELECT idUsuario,nome,senha_hash FROM usuarios WHERE login=%s and ativo = True",(login.strip(),))
    
    if not linhas or not verificar_senha(senha, linhas[0][2]):
        raise ValueError("Login ou senha Invalidos")
    return linhas[0][:2]
