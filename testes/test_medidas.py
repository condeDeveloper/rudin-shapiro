"""Os numeros do README, presos. Se o codigo mudar e o numero mudar, quebra aqui."""

from fractions import Fraction

import pytest

from rudinshapiro.medidas import golay, merito, multiplicidades, quatro_potencias, recordes, recordes_rapido
from rudinshapiro.nucleo import somas


@pytest.fixture(scope='module')
def s():
    return somas(10 ** 6)


def test_merito_ate_16():
    assert merito(1)[2:] == (1, Fraction(2))
    assert merito(3)[2:] == (12, Fraction(8, 3))
    assert merito(16)[1:3] == (65536, 715816960)
    f = [merito(k)[3] for k in range(1, 17)]
    # Acima e abaixo de 3, alternando: par por cima, impar por baixo (de k = 3 em diante).
    assert all((x > 3) == (k % 2 == 0) for k, x in enumerate(f, 1) if k >= 3)


def test_golay_ate_16():
    assert all(golay(k) for k in range(1, 17))


def test_recordes_por_cima_sao_1010_dez(s):
    altos, _ = recordes_rapido(s)
    assert len(altos) == 11
    assert altos[-4:] == [(10922, 255), (43690, 511), (174762, 1023), (699050, 2047)]
    assert all(bin(n)[2:] == '10' * (len(bin(n)[2:]) // 2) for n, _ in altos[-6:])
    assert all(v + 1 == 2 ** (len(bin(n)) // 2) for n, v in altos[-6:])


def test_recordes_por_baixo_vem_aos_pares(s):
    _, baixos = recordes_rapido(s)
    assert len(baixos) == 19
    assert baixos[-2:] == [(436905, 514), (436906, 513)]
    assert bin(436906)[2:] == '1101010101010101010'


def test_recordes_rapido_igual_ao_de_fracao():
    t = somas(10 ** 5)
    assert recordes(t) == recordes_rapido(t)


def test_cada_k_aparece_k_vezes(s):
    assert multiplicidades(s) == (774, [])


def test_quatro_potencias(s):
    assert quatro_potencias(s) == [(k, 2 ** k) for k in range(10)]
