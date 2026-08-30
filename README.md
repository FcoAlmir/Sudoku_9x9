# Sudoku 9×9 formalizado em SAT

Projeto desenvolvido para a disciplina de Lógica para Ciências da Computação. O objetivo é formalizar o Sudoku 9×9 em Lógica Proposicional, gerar instâncias no formato DIMACS CNF e resolvê-las com o SAT solver CaDiCaL.

## Integrantes

- Francisco Almir Bezerra Leite
- Andrey Markov

## Professor

- Luís Henrique Bustamante

## Requisitos

- Python 3
- CaDiCaL
- Git
- Sistema Linux ou WSL recomendado

O projeto utiliza somente módulos da biblioteca padrão do Python. Não é necessário instalar pacotes Python adicionais.

## Estrutura do projeto

```text
Sudoku_9x9/
├── gerador.py
├── decodificador.py
├── README.md
├── instancias/
│   ├── sudoku_01.txt
│   ├── sudoku_02.txt
│   ├── sudoku_03.txt
│   ├── sudoku_04.txt
│   └── sudoku_05_unsat.txt
├── resultados/
│   ├── sudoku_01.cnf
│   ├── sudoku_01.out
│   ├── sudoku_01.tempo.txt
│   ├── sudoku_01.solucao.txt
│   └── ...
└── testes/
    └── test_gerador.py
```

## Representação das instâncias

Cada instância é representada por um arquivo de texto contendo nove linhas com nove caracteres cada.

- Os dígitos de `1` a `9` representam as pistas.
- O dígito `0` representa uma célula vazia.

Exemplo:

```text
026000000
000000170
003106000
060050803
009261700
504080060
000804300
048000000
000000940
```

## Codificação proposicional

A variável `x(i,j,k)` é verdadeira quando a célula localizada na linha `i` e coluna `j` contém o dígito `k`.

A conversão para um identificador DIMACS é feita por:

```text
id(i,j,k) = 81(i − 1) + 9(j − 1) + k
```

A formalização utiliza 729 variáveis e as seguintes famílias de cláusulas:

1. Cada célula contém pelo menos um dígito.
2. Cada célula contém no máximo um dígito.
3. Um dígito não se repete em uma linha.
4. Um dígito não se repete em uma coluna.
5. Um dígito não se repete em um bloco 3×3.
6. Cada pista é representada por uma cláusula unitária.

Antes das pistas, a fórmula possui 11.745 cláusulas. Para uma instância com `P` pistas, a quantidade total é:

```text
11745 + P
```

## Gerando um arquivo DIMACS

Execute o gerador na raiz do projeto:

```bash
python3 gerador.py 9 instancias/sudoku_01.txt > resultados/sudoku_01.cnf
```

O primeiro argumento indica o tamanho do Sudoku. Esta implementação aceita exclusivamente o tamanho `9`.

As mensagens de validação são enviadas para a saída de diagnóstico, enquanto o conteúdo DIMACS é enviado para a saída padrão. Dessa forma, o operador `>` grava no arquivo apenas a fórmula CNF.

## Instalando o CaDiCaL

O código-fonte oficial está disponível em:

https://github.com/arminbiere/cadical

Uma forma de compilar o solver é:

```bash
git clone https://github.com/arminbiere/cadical.git
cd cadical
./configure
make
```

O executável será gerado em:

```text
cadical/build/cadical
```

O solver deve ser instalado fora da pasta deste projeto para evitar um repositório Git aninhado.

## Executando o solver

Se o CaDiCaL estiver em uma pasta vizinha ao projeto:

```bash
../cadical/build/cadical --strict resultados/sudoku_01.cnf > resultados/sudoku_01.out
```

Se o comando `cadical` estiver instalado globalmente:

```bash
cadical --strict resultados/sudoku_01.cnf > resultados/sudoku_01.out
```

Para consultar o resultado:

```bash
grep "^s " resultados/sudoku_01.out
```

Uma instância solucionável produz:

```text
s SATISFIABLE
```

Uma instância contraditória produz:

```text
s UNSATISFIABLE
```

## Medindo o tempo

```bash
/usr/bin/time -p \
  -o resultados/sudoku_01.tempo.txt \
  ../cadical/build/cadical --strict resultados/sudoku_01.cnf \
  > resultados/sudoku_01.out
```

## Reconstruindo a solução

Para converter o modelo SAT em um tabuleiro:

```bash
python3 decodificador.py resultados/sudoku_01.out
```

Para exibir e salvar a solução:

```bash
python3 decodificador.py resultados/sudoku_01.out \
  | tee resultados/sudoku_01.solucao.txt
```

O decodificador deve ser utilizado somente em instâncias com resultado `SATISFIABLE`.

## Executando os testes

Na raiz do projeto:

```bash
python3 -m unittest discover -s testes -v
```

Os testes verificam:

- os limites e a unicidade dos identificadores;
- as quantidades das famílias de cláusulas;
- a codificação das pistas;
- a contagem total da fórmula;
- a decodificação das variáveis.

O resultado esperado é:

```text
Ran 8 tests
OK
```

## Experimentos

| Instância | Pistas | Variáveis | Cláusulas | Resultado | Tempo real |
|---|---:|---:|---:|---|---:|
| sudoku_01 | 27 | 729 | 11.772 | SAT | 0,01 s |
| sudoku_02 | 9 | 729 | 11.754 | SAT | 0,03 s |
| sudoku_03 | 18 | 729 | 11.763 | SAT | < 0,01 s |
| sudoku_04 | 36 | 729 | 11.781 | SAT | 0,01 s |
| sudoku_05_unsat | 28 | 729 | 11.773 | UNSAT | < 0,01 s |

Os tempos indicados como inferiores a 0,01 segundo foram exibidos como `0.00` pela ferramenta de medição.