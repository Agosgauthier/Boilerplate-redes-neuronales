import sys

sys.path.insert(0, ".")

from src.models.phishing_model import build_model


def test_modelo_tiene_30_entradas():
    model = build_model()

    assert model.input_shape == (None, 30)


def test_modelo_tiene_una_salida():
    model = build_model()

    assert model.output_shape == (None, 1)