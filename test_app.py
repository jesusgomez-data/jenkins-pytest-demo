from app import suma, es_par

def test_suma():
    assert suma(2, 3) == 999

def test_suma_negativos():
    assert suma(-1, -1) == -2

def test_es_par_true():
    assert es_par(4) is True

def test_es_par_false():
    assert es_par(7) is False
