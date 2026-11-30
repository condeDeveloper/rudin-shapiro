"""As somas ate 10^8 e o merito ate k = 18, rodados uma vez no job das tabelas.

    pytest -m pesado
"""

import pytest

from rudinshapiro import juiz
from rudinshapiro.medidas import merito, multiplicidades, recordes_rapido
from rudinshapiro.nucleo import somas

pytestmark = pytest.mark.pesado


def test_merito_17_e_18():
    for k in (17, 18):
        _, n, e, f = merito(k)
        assert e == juiz.energia_pela_formula(k)
        assert f == juiz.merito_pela_formula(k)
    assert merito(18)[2] == 11453202432


def test_somas_ate_cem_milhoes():
    s = somas(10 ** 8)
    assert min(s) == 1
    assert all(juiz.dentro_das_cotas(n, s[n]) for n in range(1, 10 ** 8))
    altos, baixos = recordes_rapido(s)
    assert (len(altos), len(baixos)) == (14, 25)
    assert altos[-1] == (44739242, 16383)
    assert baixos[-1] == (27962026, 4097)
    assert multiplicidades(s) == (7745, [])
