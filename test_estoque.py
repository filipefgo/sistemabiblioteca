from datetime import date
import pytest
import livros, usuarios, emprestimos

@pytest.fixture(autouse=True)
def limpar():
    livros.LIVROS.clear()
    usuarios.USUARIOS.clear()
    emprestimos.EMPRESTIMOS.clear()

def preparar():
    u = usuarios.cadastrar_usuario("Ana", "ana@x.com")
    l = livros.cadastrar_livro("Dom Casmurro", "Machado", 1899, 1)
    return u, l

def test_devolucao_repoe_copia():
    u, l = preparar()
    e = emprestimos.emprestar(u["id"], l["id"], date(2026, 1, 1))
    emprestimos.devolver(e["id"], date(2026, 1, 2))
    assert l["disponiveis"] == 1

def test_nao_empresta_sem_copia():
    u, l = preparar()
    emprestimos.emprestar(u["id"], l["id"])
    with pytest.raises(ValueError):
        emprestimos.emprestar(u["id"], l["id"])