from fractions import Fraction

from rudinshapiro import juiz
from rudinshapiro.nucleo import autocorrelacao, energia_lateral, serie, shapiro, somas


def test_a_oeis():
    assert juiz.impressao(serie(10001)) == juiz.A020985
    assert juiz.impressao(somas(10001)) == juiz.A020986


def test_impressao_pega_um_sinal_trocado():
    a = list(serie(10001))
    a[7777] = -a[7777]
    assert juiz.impressao(a) != juiz.A020985


def test_string_contra_bits():
    a = serie(1 << 15)
    assert all(juiz.r_pela_string(n) == x for n, x in enumerate(a))


def test_autocorrelacao_contra_os_dois_lacos():
    for k in range(11):
        p, q = shapiro(k)
        assert autocorrelacao(p) == juiz.autocorrelacao_direta(p)
        assert autocorrelacao(q) == juiz.autocorrelacao_direta(q)


def test_autocorrelacao_de_sequencia_qualquer():
    a = [1, -1, -1, 1, 1, 1, -1, 1, -1, -1, -1, 1, 1]
    assert autocorrelacao(a) == juiz.autocorrelacao_direta(a)


def test_formula_fechada_do_merito():
    for k in range(1, 15):
        p, _ = shapiro(k)
        e = energia_lateral(p)
        assert e == juiz.energia_pela_formula(k)
        assert Fraction(len(p) ** 2, 2 * e) == juiz.merito_pela_formula(k)


def test_cotas_de_brillhart_e_morton():
    s = somas(1 << 16)
    assert all(juiz.dentro_das_cotas(n, s[n]) for n in range(1, 1 << 16))


def test_cotas_recusam_o_que_passa():
    assert not juiz.dentro_das_cotas(10, 8)     # 64 > 60
    assert not juiz.dentro_das_cotas(100, 7)    # 300 > 245
