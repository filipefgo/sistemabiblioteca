# Plano de Testes - Sistema de Biblioteca

**Disciplina:** Teste e Manutenção de Software
**Grupo:** Matheus Henrique, Filipe Cerqueira e Lucas Henrique
**Data:** 10/12/2026

## 1. Escopo

Sistema de biblioteca em Python com livros, usuários, empréstimos, multas e relatórios, com interface web em `http://localhost:8000` (`python web.py`).

Módulos testados: `livros.py`, `usuarios.py`, `emprestimos.py`, `relatorios.py`, `storage.py` e as rotas da API em `web.py`.

Fora do escopo: aparência visual (CSS) e desempenho.

## 2. Estratégia

| Tipo | Como será aplicado |
|------|--------------------|
| Unitário | Funções isoladas (`calcular_multa`, `buscar_por_titulo`, `taxa_ocupacao`...) com PyTest |
| Integração | Fluxo emprestar → devolver e conferir o estoque; relatórios sobre empréstimos reais |
| Caixa-preta | Uso pela interface web e pela API, sem olhar o código |
| Caixa-branca | Leitura do código para achar condições suspeitas (`>`, `+ 1`, `sorted` sem `reverse`) e depois confirmar rodando |

## 3. Ambiente

- Windows, VS Code, Python 3.13.3, pytest 9.2.0, pytest-cov 7.1.0
- **Estado inicial (antes):** `collected 0 items` / `no tests ran`, ou seja, 0 testes e nenhuma cobertura medida
- Os testes automatizados não devem usar o arquivo real `dados\biblioteca.json`

## 4. Casos de teste

| ID | Função / tela | Entrada | Resultado esperado | Resultado obtido | Situação |
|----|---------------|---------|--------------------|------------------|----------|
| CT01 | `calcular_multa` / `devolver` | Empréstimo em 01/01/2026 (prevista 15/01), devolvido em 16/01 (1 dia de atraso) | Multa de 0.5 | 1.0 | FALHOU |
| CT02 | `devolver` | Livro com 1 cópia, emprestar e devolver | `disponiveis` volta a 1 | `disponiveis` ficou 0 | FALHOU |
| CT03 | `emprestar` (limite) | Mesmo usuário faz 4 empréstimos (limite é 3) | O 4º dá erro "Limite de emprestimos atingido" | Os 4 passaram; `len(emprestimos_ativos_do_usuario(1))` = 4 | FALHOU |
| CT04 | `emprestar` (estoque) | Livro com 1 cópia, emprestar 2 vezes | O 2º dá erro (sem cópia disponível) | O 2º passou; `disponiveis` = -1 | FALHOU |
| CT05 | `buscar_por_titulo` | Livro "Dom Casmurro" cadastrado, busca `"dom"` | Lista com "Dom Casmurro" | `[]` | FALHOU |
| CT06 | `taxa_ocupacao` | Nenhum livro cadastrado | Retorno seguro (por exemplo 0), sem erro | `ZeroDivisionError: division by zero` | FALHOU |
| CT07 | `livros_mais_emprestados(1)` | Livro A emprestado 2x, livro B 1x | `[('A', 2)]` | `[('B', 1)]` | FALHOU |
| CT08 | Tela Livros, campo de busca | Digitar `toto` (minúsculo) com o livro "Toto" cadastrado | O livro "Toto" aparece | Não apareceu (com `Toto` maiúsculo apareceu) | FALHOU |
| CT09 | Tela Livros, cadastro | Título "Livro Teste", autor "Autor Teste", ano 2000, cópias 1 | Livro cadastrado | Livro cadastrado | PASSOU |
| CT10 | Tela Livros, cadastro | Título em branco, demais campos preenchidos | Cadastro recusado com aviso | O navegador pediu para preencher o campo (validação do navegador, não do sistema) | PASSOU |

## 5. Defeitos encontrados

Cada defeito será aberto como issue no GitHub.

| Defeito | Caso | Gravidade | Tipo de manutenção |
|---------|------|-----------|--------------------|
| Multa cobra 1 dia a mais | CT01 | Alta | Corretiva |
| Devolução não repõe o estoque | CT02 | Alta | Corretiva |
| Limite de 3 empréstimos deixa passar o 4º | CT03 | Média | Corretiva |
| Empréstimo sem cópia disponível (estoque negativo) | CT04 | Alta | Corretiva |
| Busca por título diferencia maiúscula de minúscula | CT05, CT08 | Média | Corretiva |
| `taxa_ocupacao` divide por zero sem livros | CT06 | Média | Corretiva |
| "Mais emprestados" mostra os menos emprestados | CT07 | Média | Corretiva |

## 6. Pontos suspeitos ainda não testados

- `storage.py`: o caminho `"dados\\biblioteca.json"` usa barra do Windows (possível problema no Linux/CI). Tipo: adaptativa.
- `relatorios.py`: `datetime.utcnow()` é uma forma antiga de pegar a data, e `import os, sys` não é usado. Tipo: adaptativa/preventiva.
- `POST /api/livros`: não valida `copias` nem `ano` (aceitaria 0 ou negativo?). Falta testar.