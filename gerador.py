import sys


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


def main():
    if len(sys.argv) != 2:
        print(
            "Uso: python3 gerador.py caminho_da_instancia",
            file=sys.stderr,
        )
        sys.exit(1)

    caminho = sys.argv[1]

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


if __name__ == "__main__":
    main()