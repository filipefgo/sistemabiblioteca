import pytest
import livros

@pytest.fixture(autouse=True)
def limpar():
    livros.LIVROS.clear()

def test_busca_por_autor_ignora_maiusculas():
    livros.cadastrar_livro("Dom Casmurro", "Machado de Assis", 1899)
    livros.cadastrar_livro("Vidas Secas", "Graciliano Ramos", 1938)
    resultado = livros.buscar_por_autor("MACHADO")
    assert len(resultado) == 1
    assert resultado[0]["titulo"] == "Dom Casmurro"

def test_busca_por_autor_sem_resultado():
    livros.cadastrar_livro("Vidas Secas", "Graciliano Ramos", 1938)
    assert livros.buscar_por_autor("Clarice") == []