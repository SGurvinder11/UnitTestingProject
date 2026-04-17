import pytest
from app import add, subtract, multiply, divide, is_even, factorial


# ---------------- ADDITION ----------------
def test_add_positive():
    assert add(5, 3) == 8

def test_add_negative():
    assert add(-5, -3) == -8

def test_add_mixed():
    assert add(-5, 10) == 5

def test_add_zero():
    assert add(0, 0) == 0


# ---------------- SUBTRACTION ----------------
def test_subtract_positive():
    assert subtract(10, 4) == 6

def test_subtract_negative():
    assert subtract(-5, -3) == -2

def test_subtract_zero():
    assert subtract(5, 0) == 5


# ---------------- MULTIPLICATION ----------------
def test_multiply_positive():
    assert multiply(4, 5) == 20

def test_multiply_negative():
    assert multiply(-2, 5) == -10

def test_multiply_zero():
    assert multiply(100, 0) == 0


# ---------------- DIVISION ----------------
def test_divide_positive():
    assert divide(10, 2) == 5

def test_divide_float():
    assert divide(7, 2) == 3.5

def test_divide_negative():
    assert divide(-10, 2) == -5

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)


# ---------------- EVEN CHECK ----------------
def test_even_true():
    assert is_even(4) == True

def test_even_false():
    assert is_even(5) == False

def test_even_zero():
    assert is_even(0) == True


# ---------------- FACTORIAL ----------------
def test_factorial_zero():
    assert factorial(0) == 1

def test_factorial_one():
    assert factorial(1) == 1

def test_factorial_five():
    assert factorial(5) == 120

def test_factorial_large():
    assert factorial(7) == 5040

def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-3)