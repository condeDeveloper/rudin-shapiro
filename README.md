# rudin-shapiro

A sequência de Rudin-Shapiro, as somas parciais e os polinômios de Shapiro, em Python
3.10+ sem dependência nenhuma. A autocorrelação sai de um único produto de inteiros
grandes e confere a fórmula fechada do fator de mérito até 262.144 coeficientes. As
somas parciais são varridas até 10^8, contra as cotas de Brillhart e Morton.

## O que é

r(n) vale -1 quando a escrita binária de n tem um número ímpar de pares "11", contando
os pares sobrepostos, e +1 quando o número é par. `7 = 111` tem dois pares, então
r(7) = +1. `11 = 1011` tem um, então r(11) = -1. Os pares sobrepostos de n são os bits 1
de `n & (n >> 1)`, então r(n) sai de uma contagem de bits, sem olhar a string.

s(n) = r(0) + ... + r(n) é a soma parcial.

Os **polinômios de Shapiro** começam com P_0 = Q_0 = 1 e seguem
`P_(k+1) = P_k + x^(2^k) Q_k` e `Q_(k+1) = P_k - x^(2^k) Q_k`. Os coeficientes de P_k são
r(0), ..., r(2^k - 1). O par (P_k, Q_k) é um par complementar de Golay: as
autocorrelações dos dois se cancelam.

## Os quatro achados

- **O fator de mérito exato bate com a fórmula fechada de k = 1 a 18 e cruza o 3 a cada
  passo.** O fator de mérito de P_k, n² / (2 · soma de c_u²), vale 3 / (1 - (-1/2)^k):
  fica acima de 3 em todo k par e abaixo em todo k ímpar. Em k = 18 são 262.144
  coeficientes, a soma de c_u² dá 11.453.202.432 e o mérito, 3,000011.
- **As somas parciais nunca saem das cotas de Brillhart e Morton até 10^8.** Elas
  ficam entre raiz(3/5) · raiz(n) e raiz(6) · raiz(n) e nunca chegam a zero. Os
  recordes por cima caem sempre em n = 1010...10 em binário, com s(n) = 2^m - 1, e o
  último antes de 10^8 é s(44.739.242) = 16.383, 2,449340 vezes a raiz de n, a 0,00015
  de raiz(6). Os recordes por baixo vêm em pares vizinhos, `...01001` e `...01010`, e
  descem até 0,774786, a 0,0002 de raiz(3/5).
- **Cada valor k aparece exatamente k vezes entre as somas parciais.** O 1 aparece uma
  vez, o 2 duas vezes, e assim até 7.745. O corte vem da cota de baixo: s(n) = k exige
  3n <= 5k², então depois de 10^8 nenhum k até 7.745 aparece de novo.
- **A autocorrelação de P_k e a de Q_k se cancelam em todo deslocamento.** Isso vale de
  k = 1 a 18, e s(4^k - 1) = 2^k em todo k até 13.

## Como a autocorrelação vira uma multiplicação

c_u = soma de a_i · a_(i+u) é o coeficiente n - 1 + u do produto a(x) · a_reverso(x).
Com coeficientes ±1, o polinômio se divide em duas partes de 0 e 1, a positiva e a
negativa. Cada parte vira um número com alguns bytes por coeficiente, e o produto é
uma multiplicação de inteiros grandes do Python. Para k = 17, com 131.072
coeficientes, são 2 s.

## Os juízes

- **A string**: `r_pela_string` escreve n em binário e conta os "11" andando a string.
  Confere r(n) para n < 2^16.
- **Os dois laços** da definição de c_u, conferindo a multiplicação até k = 11.
- **A fórmula fechada** do fator de mérito, de Høholdt, Jensen e Justesen (1985), em
  frações exatas.
- **As cotas** de Brillhart e Morton (1978), em conta inteira: 3n <= 5s² e s² <= 6n.
- **A OEIS**: r(0..10.000) contra A020985 e s(0..10.000) contra A020986, guardadas
  como impressão digital (quantos termos, soma e hash módulo 2^61 - 1).

## Fator de mérito

| k | coeficientes | soma de c_u² | fator de mérito |
|---|---|---|---|
| 1 | 2 | 1 | 2,000000 |
| 2 | 4 | 2 | 4,000000 |
| 3 | 8 | 12 | 2,666667 |
| 4 | 16 | 40 | 3,200000 |
| 8 | 256 | 10.880 | 3,011765 |
| 12 | 4.096 | 2.795.520 | 3,000733 |
| 16 | 65.536 | 715.816.960 | 3,000046 |
| 17 | 131.072 | 2.863.333.376 | 2,999977 |
| 18 | 262.144 | 11.453.202.432 | 3,000011 |

## Recordes de s(n) / raiz(n) até 10^8

Por cima, os últimos 6 de 14:

| n | binário | s(n) | s(n) / raiz(n) |
|---|---|---|---|
| 174.762 | 101010101010101010 | 1.023 | 2,447102 |
| 699.050 | 10101010101010101010 | 2.047 | 2,448295 |
| 2.796.202 | 1010101010101010101010 | 4.095 | 2,448892 |
| 11.184.810 | 101010101010101010101010 | 8.191 | 2,449191 |
| 44.739.242 | 10101010101010101010101010 | 16.383 | 2,449340 |

Por baixo, os últimos 6 de 25:

| n | binário | s(n) | s(n) / raiz(n) |
|---|---|---|---|
| 1.747.625 | 110101010101010101001 | 1.026 | 0,776110 |
| 1.747.626 | 110101010101010101010 | 1.025 | 0,775353 |
| 6.990.505 | 11010101010101010101001 | 2.050 | 0,775353 |
| 6.990.506 | 11010101010101010101010 | 2.049 | 0,774975 |
| 27.962.025 | 1101010101010101010101001 | 4.098 | 0,774975 |
| 27.962.026 | 1101010101010101010101010 | 4.097 | 0,774786 |

raiz(6) = 2,449490 e raiz(3/5) = 0,774597.

## O que as medidas me corrigiram

- **Montei o inteiro grande com um laço quadrático.** A primeira versão empilhava os
  coeficientes com `x = (x << b) | c`, um por um, e cada deslocamento copia o número
  inteiro. Com k = 15 a autocorrelação levou 22 s, e com k = 16 levou 107 s, quando a
  multiplicação em si leva menos de um. Trocar por um `bytearray` com um coeficiente a
  cada b bytes e um único `int.from_bytes` baixou k = 16 para 0,67 s.

## Rodar

```bash
pip install -e ".[dev]"
pytest                                  # a bateria rápida, uns 10 s
pytest -m pesado                        # somas até 10^8 e mérito até k = 18
python -m rudinshapiro                  # r e s de 0 a 31
python -m rudinshapiro 44739242
python -m rudinshapiro merito 16
python ferramentas/medidor.py --tudo
```

## Mapa

| arquivo | o que faz |
|---|---|
| `rudinshapiro/nucleo.py` | r(n), a série, as somas, os polinômios e a autocorrelação por inteiro grande |
| `rudinshapiro/juiz.py` | a string, os dois laços, a fórmula do mérito, as cotas e a OEIS |
| `rudinshapiro/medidas.py` | mérito, Golay, recordes, multiplicidades |
| `ferramentas/medidor.py` | imprime as tabelas deste README |
| `testes/test_medidas.py` | os números acima, presos |
| `testes/test_pesados.py` | somas até 10^8, uns 5 min |

24 testes. MIT.
