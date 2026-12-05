from collections import Counter
from datetime import datetime
from pathlib import Path


def calcular_ranking(emprestimos, mes, ano):
    """
    Calcula o ranking dos livros mais emprestados
    em determinado mês e ano.

    Args:
        emprestimos (list): Lista de empréstimos registrados.
        mes (int): Mês desejado.
        ano (int): Ano desejado.

    Returns:
        list: Livros organizados por quantidade de empréstimos.
    """

    emprestimos_mes = []

    for emprestimo in emprestimos:
        data = datetime.strptime(
            emprestimo["data_emprestimo"], "%d/%m/%Y"
        )

        if data.month == mes and data.year == ano:
            emprestimos_mes.append(emprestimo["livro"])

    ranking = Counter(emprestimos_mes)

    return ranking.most_common()


def gerar_relatorio(emprestimos, mes, ano):
    """
    Gera e exporta um relatório mensal dos livros
    mais emprestados da Biblioteca Leia+.

    Args:
        emprestimos (list): Lista de empréstimos.
        mes (int): Mês do relatório.
        ano (int): Ano do relatório.
    """

    ranking = calcular_ranking(emprestimos, mes, ano)

    linhas = [
        "======================================",
        "           BIBLIOTECA LEIA+",
        "      LIVROS MAIS EMPRESTADOS",
        "======================================",
        f"Período: {mes:02d}/{ano}",
        ""
    ]

    if not ranking:
        linhas.append("Nenhum empréstimo registrado neste período.")

    else:
        for posicao, (livro, quantidade) in enumerate(ranking, 1):
            linhas.append(
                f"{posicao}º - {livro}: {quantidade} empréstimo(s)"
            )

    total = sum(quantidade for livro, quantidade in ranking)

    linhas.extend([
        "",
        "--------------------------------------",
        f"Total de empréstimos: {total}",
        "======================================"
    ])

    conteudo = "\n".join(linhas)

    print(conteudo)

    pasta = Path("relatorios_gerados")
    pasta.mkdir(exist_ok=True)

    arquivo = pasta / f"relatorio_{mes:02d}_{ano}.txt"

    with open(arquivo, "w", encoding="utf-8") as documento:
        documento.write(conteudo)

    print(f"\nRelatório exportado: {arquivo}")