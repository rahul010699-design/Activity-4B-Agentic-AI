import pytest

from app.tools import calculate, lookup_document


def test_calculator_addition():
    assert calculate("12 + 5") == "17"

def test_calculator_order_of_operations():
    assert calculate("(10 + 2) * 3") == "36"

def test_calculator_rejects_code():
    with pytest.raises((ValueError, SyntaxError)):
        calculate("__import__('os').getcwd()")

def test_calculator_rejects_large_exponent():
    with pytest.raises(ValueError):
        calculate("2 ** 20")

def test_document_lookup():
    assert "Activity 4B" in lookup_document("Activity 4B")
