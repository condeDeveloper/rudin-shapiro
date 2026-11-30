from rudinshapiro.nucleo import autocorrelacao, energia_lateral, r, serie, shapiro, somas


def test_primeiros_termos():
    assert list(serie(16)) == [1, 1, 1, -1, 1, 1, -1, 1, 1, 1, 1, -1, -1, -1, 1, -1]
    assert list(somas(8)) == [1, 2, 3, 2, 3, 4, 3, 4]


def test_r_pelos_bits_e_pela_recorrencia():
    a = serie(1 << 14)
    assert all(r(n) == x for n, x in enumerate(a))


def test_tres_e_onze():
    assert r(3) == -1          # 11: um par
    assert r(7) == 1           # 111: dois pares sobrepostos
    assert r(0b1011) == -1


def test_polinomios_de_shapiro():
    p, q = shapiro(0)
    assert (p, q) == ([1], [1])
    p, q = shapiro(2)
    assert p == [1, 1, 1, -1]
    assert q == [1, 1, -1, 1]
    for k in range(12):
        assert shapiro(k)[0] == list(serie(1 << k))


def test_autocorrelacao_pequena():
    assert autocorrelacao([1, 1]) == [2, 1]
    assert autocorrelacao([1, 1, 1, -1]) == [4, 1, 0, -1]
    assert autocorrelacao([1, -1, -1]) == [3, 0, -1]


def test_c0_e_o_comprimento():
    for k in range(10):
        p, q = shapiro(k)
        assert autocorrelacao(p)[0] == len(p)
        assert autocorrelacao(q)[0] == len(q)


def test_energia():
    assert energia_lateral(shapiro(3)[0]) == 12
    assert energia_lateral(shapiro(4)[0]) == 40
