"""Linha de comando.

    python -m rudinshapiro               r(n) e s(n) de 0 a 31, com o binario
    python -m rudinshapiro 6990505       r, s e s/raiz(n) de um numero
    python -m rudinshapiro merito 16     fator de merito exato de P_1..P_16
"""

import sys

from .medidas import merito
from .nucleo import r, somas


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if not args:
        s = somas(32)
        for n in range(32):
            print('%2d  %6s  r = %+d  s = %d' % (n, bin(n)[2:], r(n), s[n]))
    elif args[0] == 'merito':
        k_max = int(args[1]) if len(args) > 1 else 14
        for k in range(1, k_max + 1):
            _, n, e, f = merito(k)
            print('P_%d: %d coeficientes, soma de c_u^2 = %d, merito %s = %.6f' % (k, n, e, f, f))
    else:
        n = int(args[0])
        s = somas(n + 1)[n]
        print('n = %d (%s): r = %+d, s = %d, s/raiz(n) = %.6f' % (n, bin(n)[2:], r(n), s, s / max(n, 1) ** 0.5))
    return 0


if __name__ == '__main__':
    sys.exit(main())
