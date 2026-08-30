import unittest
from pathlib import Path

from gerador import (
    gerar_clausulas_blocos,
    gerar_clausulas_celula_ao_menos_um,
    gerar_clausulas_celula_no_maximo_um,
    gerar_clausulas_colunas,
    gerar_clausulas_linhas,
    gerar_clausulas_pistas,
    gerar_todas_clausulas,
    id_variavel,
    ler_tabuleiro,
)

from decodificador import decodificar_variavel


RAIZ_PROJETO = Path(__file__).resolve().parent.parent

CAMINHO_INSTANCIA = (
    RAIZ_PROJETO
    / "instancias"
    / "sudoku_01.txt"
)


class TesteGerador(unittest.TestCase):
    def setUp(self):
        self.tabuleiro = ler_tabuleiro(CAMINHO_INSTANCIA)

    def test_limites_da_identificacao(self):
        self.assertEqual(id_variavel(1, 1, 1), 1)
        self.assertEqual(id_variavel(1, 2, 1), 10)
        self.assertEqual(id_variavel(9, 9, 9), 729)

    def test_identificadores_sao_unicos(self):
        identificadores = {
            id_variavel(linha, coluna, valor)
            for linha in range(1, 10)
            for coluna in range(1, 10)
            for valor in range(1, 10)
        }

        self.assertEqual(len(identificadores), 729)
        self.assertEqual(min(identificadores), 1)
        self.assertEqual(max(identificadores), 729)

    def test_clausulas_ao_menos_um(self):
        clausulas = gerar_clausulas_celula_ao_menos_um()

        self.assertEqual(len(clausulas), 81)
        self.assertEqual(clausulas[0], list(range(1, 10)))
        self.assertEqual(clausulas[-1], list(range(721, 730)))

    def test_clausulas_no_maximo_um(self):
        clausulas = gerar_clausulas_celula_no_maximo_um()

        self.assertEqual(len(clausulas), 2916)
        self.assertEqual(clausulas[0], [-1, -2])
        self.assertEqual(clausulas[-1], [-728, -729])

    def test_quantidades_das_restricoes(self):
        self.assertEqual(
            len(gerar_clausulas_linhas()),
            2916,
        )

        self.assertEqual(
            len(gerar_clausulas_colunas()),
            2916,
        )

        self.assertEqual(
            len(gerar_clausulas_blocos()),
            2916,
        )

    def test_quantidade_de_pistas(self):
        clausulas = gerar_clausulas_pistas(
            self.tabuleiro
        )

        self.assertEqual(len(clausulas), 27)
        self.assertEqual(clausulas[0], [11])
        self.assertEqual(clausulas[-1], [715])

    def test_quantidade_total(self):
        clausulas = gerar_todas_clausulas(
            self.tabuleiro
        )

        self.assertEqual(len(clausulas), 11772)

    def test_decodificacao_de_variaveis(self):
        self.assertEqual(
            decodificar_variavel(1),
            (1, 1, 1),
        )

        self.assertEqual(
            decodificar_variavel(10),
            (1, 2, 1),
        )

        self.assertEqual(
            decodificar_variavel(729),
            (9, 9, 9),
        )


if __name__ == "__main__":
    unittest.main()