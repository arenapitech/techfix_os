from getpass import getpass
from banco import conectar
from servicos.usuarios import cadastrar_usuario


def main():
    nome = input("Nome: ")
    login = input("Login: ")
    senha = getpass("Senha (mínimo 8 caracteres): ")
    if senha != getpass("Confirme a senha: "):
        raise SystemExit("As senhas não conferem.")
    db = conectar()
    try:
        numero = cadastrar_usuario(db, nome, login, senha)
        print(f"Usuário {numero} criado.")
    finally:
        db.close()


if __name__ == '__main__':
    main()
