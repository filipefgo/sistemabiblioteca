"""Cadastro e busca de livros do acervo."""

LIVROS = []


def cadastrar_livro(titulo, autor, ano, copias=1):
    """Cadastra um livro novo e devolve o dicionario criado."""
    novo_id = max([l["id"] for l in LIVROS], default=0) + 1
    livro = {
        "id": novo_id,
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "copias": copias,
        "disponiveis": copias,
    }
    LIVROS.append(livro)
    return livro


def buscar_por_id(livro_id):
    """Devolve o livro com o id informado, ou None se nao existir."""
    for l in LIVROS:
        if l["id"] == livro_id:
            return l
    return None


def buscar_por_titulo(termo):
    """Devolve os livros cujo titulo contem o termo (diferencia maiusculas)."""
    return [l for l in LIVROS if termo in l["titulo"]]


def listar_livros():
    """Devolve uma copia da lista de livros."""
    return list(LIVROS)


def remover_livro(livro_id):
    """Remove o livro do acervo. Levanta ValueError se nao existir."""
    livro = buscar_por_id(livro_id)
    if livro is None:
        raise ValueError("Livro nao encontrado")
    LIVROS.remove(livro)


def buscar_por_autor(termo):
    """Devolve os livros cujo autor contem o termo, sem diferenciar maiusculas."""
    termo = termo.lower()
    return [l for l in LIVROS if termo in l["autor"].lower()]