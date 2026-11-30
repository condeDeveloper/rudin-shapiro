"""Medidor: as tabelas do README, conferidas contra o juiz.

    python ferramentas/medidor.py          somas ate 10^6 e merito ate k = 16 (uns 15 s)
    python ferramentas/medidor.py --tudo   somas ate 10^8 e merito ate k = 18 (uns 4 min)

Sai com codigo 1 se alguma conferencia NAO BATE.
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rudinshapiro import juiz  # noqa: E402
from rudinshapiro.medidas import golay, merito, multiplicidades, quatro_potencias, recordes_rapido  # noqa: E402
from rudinshapiro.nucleo import autocorrelacao, r, serie, shapiro, somas  # noqa: E402

FALHAS = []


def confere(nome, ok):
    print('- %s: %s' % (nome, 'bate' if ok else 'NAO BATE'))
    if not ok:
        FALHAS.append(nome)


def pt(x):
    return format(x, ',').replace(',', '.')


def main():
    tudo = '--tudo' in sys.argv
    n_somas = 10 ** 8 if tudo else 10 ** 6
    k_max = 18 if tudo else 16
    t0 = time.time()

    print('## Conferencias')
    print()
    a = serie(10001)
    confere('r(0..10.000) contra A020985', juiz.impressao(a) == juiz.A020985)
    confere('s(0..10.000) contra A020986', juiz.impressao(somas(10001)) == juiz.A020986)
    confere('r(n) pela string, n < 2^16', all(juiz.r_pela_string(n) == x for n, x in enumerate(serie(1 << 16))))
    confere('r(n) pelos bits, n < 2^16', all(r(n) == x for n, x in enumerate(serie(1 << 16))))
    confere('P_k igual a r(0..2^k - 1), k = 0..20', all(shapiro(k)[0] == list(serie(1 << k)) for k in range(21)))
    confere('autocorrelacao por inteiro grande contra os dois lacos, k = 0..11',
            all(autocorrelacao(p) == juiz.autocorrelacao_direta(p) for p in (shapiro(k)[0] for k in range(12))))

    print()
    print('## Fator de merito dos polinomios de Shapiro')
    print()
    print('| k | coeficientes | soma de c_u^2 | formula | fator de merito |')
    print('|---|---|---|---|---|')
    ok = True
    for k in range(1, k_max + 1):
        _, n, e, f = merito(k)
        bate = e == juiz.energia_pela_formula(k) and f == juiz.merito_pela_formula(k)
        ok = ok and bate
        print('| %d | %s | %s | %s | %.6f |' % (k, pt(n), pt(e), 'bate' if bate else 'NAO BATE', f))
    confere('energia e merito pela formula fechada, k = 1..%d' % k_max, ok)
    confere('P_k e Q_k complementares (Golay), k = 1..%d' % k_max, all(golay(k) for k in range(1, k_max + 1)))

    print()
    print('## Somas parciais ate %s' % pt(n_somas))
    print()
    s = somas(n_somas)
    confere('nenhuma soma parcial e zero ou negativa', min(s) >= 1)
    confere('raiz(3/5) <= s(n)/raiz(n) <= raiz(6) em todo n',
            all(juiz.dentro_das_cotas(n, s[n]) for n in range(1, n_somas)))
    altos, baixos = recordes_rapido(s)
    print()
    print('Recordes de s(n)/raiz(n) por cima (os ultimos 8 de %d):' % len(altos))
    print()
    print('| n | binario | s(n) | s(n)/raiz(n) |')
    print('|---|---|---|---|')
    for n, v in altos[-8:]:
        print('| %s | %s | %s | %.6f |' % (pt(n), bin(n)[2:], pt(v), v / n ** 0.5))
    print()
    print('Recordes por baixo (os ultimos 8 de %d):' % len(baixos))
    print()
    print('| n | binario | s(n) | s(n)/raiz(n) |')
    print('|---|---|---|---|')
    for n, v in baixos[-8:]:
        print('| %s | %s | %s | %.6f |' % (pt(n), bin(n)[2:], pt(v), v / n ** 0.5))

    k_ok, falhas = multiplicidades(s)
    print()
    print('Cada k de 1 a %s aparece exatamente k vezes: %s' % (pt(k_ok), 'sim' if not falhas else falhas[:10]))
    print()
    print('s(4^k - 1): %s' % ', '.join('%d -> %s' % (k, pt(v)) for k, v in quatro_potencias(s)))

    print()
    print('(%.1f s)' % (time.time() - t0))
    if FALHAS:
        print('NAO BATE: %s' % ', '.join(FALHAS))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
