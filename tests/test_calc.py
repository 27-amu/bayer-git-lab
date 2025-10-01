import pytest
from app.calc import fringe

def test_fringe_default():
    assert fringe(100) == 134.4

def test_fringe_custom_rate():
    assert fringe(200, 0.10) == 220.0

def test_fringe_float_inputs():
    assert fringe(123.45, 0.20) == 148.14

def test_fringe_bad_input():
    with pytest.raises(ValueError):
        fringe("x", 0.1)
