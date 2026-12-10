"""Emprestimos, devolucoes e calculo de multas."""

from datetime import date, timedelta

import livros
import usuarios

EMPRESTIMOS = []

PRAZO_DIAS = 14
LIMITE_EMPRESTIMOS = 3
MULTA_POR_DIA = 0.5


def emprestimos_ativos_do_usuario(usuario_id):
    """Devolve os emprestimos ainda nao devolvidos do usuario."""
    return [e for e in EMPRESTIMOS
            if e["usuario_id"] == usuario_id and e["devolvido_em"] is None]


def emprestar(usuario_id, livro_id, data=None):
    """Registra um emprestimo e baixa uma copia do estoque do livro.

    Levanta ValueError se o usuario ou o livro nao existirem, se nao houver
    copia disponivel ou se o usuario passar do limite de emprestimos.
    """
    if data is None:
        data = date.today()
    u = usuarios.buscar_por_id(usuario_id)
    if u is None:
        raise ValueError("Usuario nao encontrado")
    l = livros.buscar_por_id(livro_id)
    if l is None:
        raise ValueError("Livro nao encontrado")
    if l["disponiveis"] <= 0:
        raise ValueError("Livro sem copias disponiveis")
    if len(emprestimos_ativos_do_usuario(usuario_id)) > LIMITE_EMPRESTIMOS:
        raise ValueError("Limite de emprestimos atingido")
    l["disponiveis"] = l["disponiveis"] - 1
    novo_id = max([e["id"] for e in EMPRESTIMOS], default=0) + 1
    emp = {
        "id": novo_id,
        "usuario_id": usuario_id,
        "livro_id": livro_id,
        "data_emprestimo": data,
        "data_prevista": data + timedelta(days=PRAZO_DIAS),
        "devolvido_em": None,
    }
    EMPRESTIMOS.append(emp)
    return emp


def calcular_multa(emp, data_devolucao):
    """Calcula a multa pelos dias de atraso. Sem atraso, devolve 0.0."""
    if data_devolucao > emp["data_prevista"]:
        dias = (data_devolucao - emp["data_prevista"]).days + 1
        return dias * MULTA_POR_DIA
    return 0.0


def devolver(emprestimo_id, data=None):
    """Registra a devolucao, repoe a copia ao estoque e devolve a multa."""
    if data is None:
        data = date.today()
    for e in EMPRESTIMOS:
        if e["id"] == emprestimo_id:
            if e["devolvido_em"] is not None:
                raise ValueError("Emprestimo ja devolvido")
            e["devolvido_em"] = data
            l = livros.buscar_por_id(e["livro_id"])
            if l is not None:
                l["disponiveis"] += 1
            return calcular_multa(e, data)
    raise ValueError("Emprestimo nao encontrado")