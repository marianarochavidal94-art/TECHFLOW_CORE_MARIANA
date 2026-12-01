import os

def limpar_tela():
    """Limpa a tela do terminal."""
    os.system("cls" if os.name == "nt" else "clear")

def exibir_cabecalho(titulo):
    """Exibe um cabeçalho formatado no terminal."""
    print("=" * 40)
    print(titulo.center(40))
    print("=" * 40)

def validar_texto(texto):
    """Verifica se um texto foi preenchido corretamente."""
    return bool(texto and texto.strip())

def validar_prioridade(prioridade):
    """Verifica se a prioridade informada é válida."""
    prioridades_validas = ("alta", "media", "baixa")
    return prioridade.strip().lower() in prioridades_validas

def formatar_cep(cep):
    """Formata um CEP válido no padrão 00000-000."""
    cep_numerico = "".join(caractere for caractere in cep if caractere.isdigit())

    if len(cep_numerico) != 8:
        return None

    return f"{cep_numerico[:5]}-{cep_numerico[5:]}"

