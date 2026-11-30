"""As medidas do README. Cada funcao devolve numeros; o medidor so imprime."""

from collections import Counter
from fractions import Fraction
from math import isqrt

from .nucleo import autocorrelacao, energia_lateral, shapiro, somas


def merito(k):
    """(k, comprimento, energia lateral, fator de merito exato) de P_k."""
    p, _ = shapiro(k)
    n = len(p)
    e = energia_lateral(p)
    return k, n, e, Fraction(n * n, 2 * e)


def golay(k):
    """True se c_u(P_k) + c_u(Q_k) = 0 para todo u >= 1 (par complementar)."""
    p, q = shapiro(k)
    cp = autocorrelacao(p)
    cq = autocorrelacao(q)
    return all(x + y == 0 for x, y in zip(cp[1:], cq[1:]))


def recordes(s):
    """Recordes de s(n)^2 / n por cima e por baixo, n >= 1: (maiores, menores),
    cada um uma lista de (n, s(n))."""
    altos = []
    baixos = []
    hi = None
    lo = None
    for n in range(1, len(s)):
        v = Fraction(s[n] * s[n], n)
        if hi is None or v > hi:
            hi = v
            altos.append((n, s[n]))
        if lo is None or v < lo:
            lo = v
            baixos.append((n, s[n]))
    return altos, baixos


def recordes_rapido(s):
    """O mesmo que `recordes`, comparando em inteiros (s^2 * m contra t^2 * n)."""
    altos = [(1, s[1])]
    baixos = [(1, s[1])]
    for n in range(2, len(s)):
        v = s[n] * s[n]
        an, as_ = altos[-1]
        if v * an > as_ * as_ * n:
            altos.append((n, s[n]))
        bn, bs = baixos[-1]
        if v * bn < bs * bs * n:
            baixos.append((n, s[n]))
    return altos, baixos


def multiplicidades(s):
    """(k_max, falhas): cada k de 1 a k_max aparece exatamente k vezes em s(0..N-1)?

    So entra k que ja nao pode mais aparecer depois de N: pela cota de baixo,
    s(n) = k exige 3n <= 5k^2, entao k e seguro quando 5k^2 < 3N."""
    n = len(s)
    c = Counter(s)
    k_max = isqrt((3 * n - 1) // 5)
    while 5 * k_max * k_max >= 3 * n:
        k_max -= 1
    falhas = [k for k in range(1, k_max + 1) if c[k] != k]
    return k_max, falhas


def quatro_potencias(s):
    """[(k, s(4^k - 1))] enquanto couber."""
    out = []
    k = 0
    while 4 ** k - 1 < len(s):
        out.append((k, s[4 ** k - 1]))
        k += 1
    return out
