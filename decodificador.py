import sys


TAMANHO = 9
QUANTIDADE_VARIAVEIS = TAMANHO ** 3


def ler_modelo(caminho):
    status = None
    variaveis_verdadeiras = set()

    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()

            if linha.startswith("s "):
                status = linha[2:].strip()

            elif linha.startswith("v "):
                partes = linha.split()[1:]

                for parte in partes:
                    literal = int(parte)

                    if literal > 0:
                        variaveis_verdadeiras.add(literal)

    if status == "UNSATISFIABLE":
        raise ValueError("A instância não possui solução.")

    if status != "SATISFIABLE":
        raise ValueError(
            "O arquivo não contém um resultado SAT válido."
        )

    return variaveis_verdadeiras


def decodificar_variavel(variavel):
    indice = variavel - 1

    linha = indice // 81 + 1
    resto = indice % 81

    coluna = resto // 9 + 1
    valor = resto % 9 + 1

    return linha, coluna, valor


def construir_tabuleiro(variaveis_verdadeiras):
    tabuleiro = [
        [0 for _ in range(TAMANHO)]
        for _ in range(TAMANHO)
    ]

    for variavel in sorted(variaveis_verdadeiras):
        if not 1 <= variavel <= QUANTIDADE_VARIAVEIS:
            continue

        linha, coluna, valor = decodificar_variavel(variavel)

        valor_anterior = tabuleiro[linha - 1][coluna - 1]

        if valor_anterior != 0:
            raise ValueError(
                f"A célula ({linha}, {coluna}) recebeu "
                "mais de um valor."
            )

        tabuleiro[linha - 1][coluna - 1] = valor

    for linha in range(TAMANHO):
        for coluna in range(TAMANHO):
            if tabuleiro[linha][coluna] == 0:
                raise ValueError(
                    f"A célula ({linha + 1}, {coluna + 1}) "
                    "não recebeu nenhum valor."
                )

    return tabuleiro


def imprimir_tabuleiro(tabuleiro):
    for indice_linha, linha in enumerate(tabuleiro):
        if indice_linha > 0 and indice_linha % 3 == 0:
            print("------+-------+------")

        partes = []

        for indice_coluna, valor in enumerate(linha):
            if indice_coluna > 0 and indice_coluna % 3 == 0:
                partes.append("|")

            partes.append(str(valor))

        print(" ".join(partes))


def main():
    if len(sys.argv) != 2:
        print(
            "Uso: python3 decodificador.py arquivo_do_solver",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        variaveis_verdadeiras = ler_modelo(sys.argv[1])

        tabuleiro = construir_tabuleiro(
            variaveis_verdadeiras
        )

        imprimir_tabuleiro(tabuleiro)

    except (OSError, ValueError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()