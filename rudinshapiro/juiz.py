"""O juiz: a definicao lida na string, a conta direta, a teoria e a OEIS.

1. `r_pela_string`: escreve n em binario e conta os "11" um por um, andando a
   string. Nao sabe de n & (n >> 1) nem da recorrencia.
2. `autocorrelacao_direta`: os dois lacos da definicao, c_u = soma a_i a_(i+u).
   Quadratica, serve ate uns 4 mil coeficientes.
3. A formula fechada do fator de merito (Hoholdt, Jensen e Justesen, 1985):
   para os polinomios de Shapiro de grau 2^k - 1,
       soma de c_u^2 (u >= 1) = (4^k - (-2)^k) / 6,
   que e o mesmo que dizer que o fator de merito vale 3 / (1 - (-1/2)^k).
4. As cotas de Brillhart e Morton (1978) para as somas parciais:
       raiz(3/5) <= s(n) / raiz(n) <= raiz(6), para n >= 1.
5. Os b-files da OEIS, guardados como impressao digital
   (quantos termos, soma e hash polinomial modulo 2^61 - 1):
   - A020985, r(0..10.000);
   - A020986, s(0..10.000).
"""

from fractions import Fraction

MOD = (1 << 61) - 1

A020985 = (10001, 181, 377766507067494988)
A020986 = (10001, 1003877, 76889561530644274)


def impressao(valores):
    h = 0
    s = 0
    n = 0
    for x in valores:
        h = (h * 1000003 + x) % MOD
        s = (s + x) % MOD
        n += 1
    return n, s, h


def r_pela_string(n):
    b = bin(n)[2:]
    pares = 0
    for i in range(len(b) - 1):
        if b[i] == '1' and b[i + 1] == '1':
            pares += 1
    return -1 if pares % 2 else 1


def autocorrelacao_direta(a):
    n = len(a)
    return [sum(a[i] * a[i + u] for i in range(n - u)) for u in range(n)]


def energia_pela_formula(k):
    return (4 ** k - (-2) ** k) // 6


def merito_pela_formula(k):
    return Fraction(3) / (1 - Fraction(-1, 2) ** k)


def dentro_das_cotas(n, s):
    """raiz(3/5) <= s / raiz(n) <= raiz(6), em conta inteira: 3n <= 5s^2 e s^2 <= 6n."""
    return 3 * n <= 5 * s * s and s * s <= 6 * n
