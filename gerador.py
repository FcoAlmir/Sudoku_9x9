import sys

CLAUSULAS_BASE = 11745
TAMANHO = 9


def id_variavel(linha, coluna, valor):
    """
    Converte x_(linha,coluna,valor) em um inteiro de 1 a 729.

    linha e coluna variam de 1 a 9.
    valor varia de 1 a 9.
    """
    return 81 * (linha - 1) + 9 * (coluna - 1) + valor


def ler_tabuleiro(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        linhas = [
            linha.strip()
            for linha in arquivo
            if linha.strip()
        ]

    if len(linhas) != TAMANHO:
        raise ValueError("O tabuleiro deve possuir exatamente 9 linhas.")

    tabuleiro = []

    for numero_linha, linha in enumerate(linhas, start=1):
        if len(linha) != TAMANHO:
            raise ValueError(
                f"A linha {numero_linha} deve possuir exatamente 9 caracteres."
            )

        if not all(caractere in "0123456789" for caractere in linha):
            raise ValueError(
                f"A linha {numero_linha} contém um caractere inválido."
            )

        tabuleiro.append([int(caractere) for caractere in linha])

    return tabuleiro


def gerar_clausulas_celula_ao_menos_um():
    clausulas = []

    for linha in range(1, TAMANHO + 1):
        for coluna in range(1, TAMANHO + 1):
            clausula = []

            for valor in range(1, TAMANHO + 1):
                variavel = id_variavel(linha, coluna, valor)
                clausula.append(variavel)

            clausulas.append(clausula)

    return clausulas


def gerar_clausulas_celula_no_maximo_um():
    clausulas = []

    for linha in range(1, TAMANHO + 1):
        for coluna in range(1, TAMANHO + 1):
            for primeiro_valor in range(1, TAMANHO + 1):
                for segundo_valor in range(
                    primeiro_valor + 1,
                    TAMANHO + 1
                ):
                    primeira_variavel = id_variavel(
                        linha,
                        coluna,
                        primeiro_valor
                    )

                    segunda_variavel = id_variavel(
                        linha,
                        coluna,
                        segundo_valor
                    )

                    clausulas.append([
                        -primeira_variavel,
                        -segunda_variavel
                    ])

    return clausulas


def imprimir_dimacs(clausulas):
    quantidade_variaveis = TAMANHO ** 3
    quantidade_clausulas = len(clausulas)

    print(
        f"p cnf {quantidade_variaveis} {quantidade_clausulas}"
    )

    for clausula in clausulas:
        print(*clausula, 0)


def gerar_clausulas_linhas():
    clausulas = []

    for linha in range(1, TAMANHO + 1):
        for valor in range(1, TAMANHO + 1):
            for primeira_coluna in range(1, TAMANHO + 1):
                for segunda_coluna in range(
                    primeira_coluna + 1,
                    TAMANHO + 1
                ):
                    primeira_variavel = id_variavel(
                        linha,
                        primeira_coluna,
                        valor
                    )

                    segunda_variavel = id_variavel(
                        linha,
                        segunda_coluna,
                        valor
                    )

                    clausulas.append([
                        -primeira_variavel,
                        -segunda_variavel
                    ])

    return clausulas


def gerar_clausulas_colunas():
    clausulas = []

    for coluna in range(1, TAMANHO + 1):
        for valor in range(1, TAMANHO + 1):
            for primeira_linha in range(1, TAMANHO + 1):
                for segunda_linha in range(
                    primeira_linha + 1,
                    TAMANHO + 1
                ):
                    primeira_variavel = id_variavel(
                        primeira_linha,
                        coluna,
                        valor
                    )

                    segunda_variavel = id_variavel(
                        segunda_linha,
                        coluna,
                        valor
                    )

                    clausulas.append([
                        -primeira_variavel,
                        -segunda_variavel
                    ])

    return clausulas


def gerar_clausulas_blocos():
    clausulas = []

    for linha_inicial in range(1, TAMANHO + 1, 3):
        for coluna_inicial in range(1, TAMANHO + 1, 3):
            celulas_do_bloco = []

            for deslocamento_linha in range(3):
                for deslocamento_coluna in range(3):
                    linha = linha_inicial + deslocamento_linha
                    coluna = coluna_inicial + deslocamento_coluna

                    celulas_do_bloco.append((linha, coluna))

            for valor in range(1, TAMANHO + 1):
                for primeira_posicao in range(len(celulas_do_bloco)):
                    for segunda_posicao in range(
                        primeira_posicao + 1,
                        len(celulas_do_bloco)
                    ):
                        primeira_linha, primeira_coluna = (
                            celulas_do_bloco[primeira_posicao]
                        )

                        segunda_linha, segunda_coluna = (
                            celulas_do_bloco[segunda_posicao]
                        )

                        primeira_variavel = id_variavel(
                            primeira_linha,
                            primeira_coluna,
                            valor
                        )

                        segunda_variavel = id_variavel(
                            segunda_linha,
                            segunda_coluna,
                            valor
                        )

                        clausulas.append([
                            -primeira_variavel,
                            -segunda_variavel
                        ])

    return clausulas


def gerar_clausulas_pistas(tabuleiro):
    clausulas = []

    for linha, valores_da_linha in enumerate(
        tabuleiro,
        start=1
    ):
        for coluna, valor in enumerate(
            valores_da_linha,
            start=1
        ):
            if valor != 0:
                variavel = id_variavel(
                    linha,
                    coluna,
                    valor
                )

                clausulas.append([variavel])

    return clausulas


def gerar_todas_clausulas(tabuleiro):
    clausulas = []

    clausulas.extend(
        gerar_clausulas_celula_ao_menos_um()
    )

    clausulas.extend(
        gerar_clausulas_celula_no_maximo_um()
    )

    clausulas.extend(
        gerar_clausulas_linhas()
    )

    clausulas.extend(
        gerar_clausulas_colunas()
    )

    clausulas.extend(
        gerar_clausulas_blocos()
    )

    clausulas.extend(
        gerar_clausulas_pistas(tabuleiro)
    )

    return clausulas


def main():
    if len(sys.argv) != 3:
        print(
            "Uso: python3 gerador.py "
            "tamanho caminho_da_instancia",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        tamanho = int(sys.argv[1])
    except ValueError:
        print(
            "Erro: o tamanho deve ser um número inteiro.",
            file=sys.stderr,
        )
        sys.exit(1)

    if tamanho != TAMANHO:
        print(
            "Erro: este gerador aceita apenas Sudoku 9x9.",
            file=sys.stderr,
        )
        sys.exit(1)

    caminho = sys.argv[2]

    try:
        tabuleiro = ler_tabuleiro(caminho)
    except (OSError, ValueError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        sys.exit(1)

    quantidade_pistas = sum(
        valor != 0
        for linha in tabuleiro
        for valor in linha
    )

    print(
        f"Tabuleiro válido: {quantidade_pistas} pistas.",
        file=sys.stderr,
    )

    clausulas = gerar_todas_clausulas(tabuleiro)

    quantidade_esperada = (
        CLAUSULAS_BASE + quantidade_pistas
    )

    if len(clausulas) != quantidade_esperada:
        print(
            "Erro: a quantidade de cláusulas geradas "
            "não corresponde à quantidade esperada.",
            file=sys.stderr,
        )
        sys.exit(1)

    imprimir_dimacs(clausulas)



if __name__ == "__main__":
    main()