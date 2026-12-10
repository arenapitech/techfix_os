

def texto(valor, campo, limite, minimo=1):
    valor = valor.strip()
    if not minimo <= len(valor) <= limite:
        raise ValueError(f"{campo}: informe de {minimo} a {limite} caracteres.")
    return valor


def opcional(valor, campo, limite):
    return texto(valor,campo, limite, 0) or None
