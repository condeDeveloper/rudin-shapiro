"""A sequencia de Rudin-Shapiro, as somas parciais e os polinomios de Shapiro.

r(n) = (-1) elevado ao numero de pares "11" (sobrepostos) na escrita binaria de n.
Os pares sobrepostos de n sao os bits 1 de n & (n >> 1), entao r(n) sai de uma
contagem de bits, sem olhar a string.

s(n) = r(0) + r(1) + ... + r(n), a soma parcial (A020986 da OEIS).

Os polinomios de Shapiro: P_0 = Q_0 = 1 e
    P_(k+1) = P_k + x^(2^k) Q_k
    Q_(k+1) = P_k - x^(2^k) Q_k
Os coeficientes de P_k sao r(0), ..., r(2^k - 1).

A autocorrelacao aperiodica c_u = soma de a_i a_(i+u) se calcula aqui por um
produto de inteiros grandes (substituicao de Kronecker): o polinomio vira um
numero com alguns bytes por coeficiente, e a multiplicacao do Python faz a
convolucao inteira.
"""

from array import array


def _bits(x):
    return bin(x).count('1')


def r(n):
    return -1 if _bits(n & (n >> 1)) & 1 else 1


def serie(n):
    """r(0), ..., r(n - 1) pela recorrencia r(2m) = r(m), r(2m+1) = (-1)^m r(m).

    Devolve um array de bytes com sinal: 10^8 termos cabem em 100 MB."""
    a = array('b', [1]) * n
    for m in range(1, n):
        h = m >> 1
        a[m] = a[h] if not (m & 1) else (a[h] if not (h & 1) else -a[h])
    return a


def somas(n):
    """s(0), ..., s(n - 1), num array de inteiros de 4 bytes."""
    a = serie(n)
    s = 0
    out = array('i', [0]) * n
    for i, x in enumerate(a):
        s += x
        out[i] = s
    return out


def shapiro(k):
    """Coeficientes de (P_k, Q_k), listas de tamanho 2^k."""
    p = [1]
    q = [1]
    for _ in range(k):
        p, q = p + q, p + [-x for x in q]
    return p, q


def _para_inteiro(coef, b):
    """Coeficientes 0/1 viram um inteiro na base 2^(8b) (indice 0 no byte 0)."""
    buf = bytearray(len(coef) * b)
    buf[::b] = bytes(coef)
    return int.from_bytes(buf, 'little')


def _de_inteiro(x, b, n):
    buf = x.to_bytes(n * b, 'little')
    return [int.from_bytes(buf[i * b:(i + 1) * b], 'little') for i in range(n)]


def autocorrelacao(a):
    """[c_0, c_1, ..., c_(n-1)] com c_u = soma_i a_i a_(i+u), para a_i em {-1, 1}."""
    n = len(a)
    b = (n.bit_length() + 2 + 7) // 8      # bytes por coeficiente
    mais = [1 if x > 0 else 0 for x in a]
    menos = [1 if x < 0 else 0 for x in a]
    ip, im = _para_inteiro(mais, b), _para_inteiro(menos, b)
    rp, rm = _para_inteiro(mais[::-1], b), _para_inteiro(menos[::-1], b)
    # a(x) * a_reverso(x): o coeficiente n - 1 + u e c_u.
    pos = ip * rp + im * rm
    neg = ip * rm + im * rp
    cp = _de_inteiro(pos >> (8 * b * (n - 1)), b, n)
    cn = _de_inteiro(neg >> (8 * b * (n - 1)), b, n)
    return [x - y for x, y in zip(cp, cn)]


def energia_lateral(a):
    """Soma de c_u^2 para u = 1..n-1, o que o fator de merito divide."""
    c = autocorrelacao(a)
    return sum(x * x for x in c[1:])
