import pytest

def test_empty_string_returns_zero():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    assert calculator.add("") == 0

def test_single_number_returns_itself():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    assert calculator.add("1") == 1

def test_two_numbers_return_sum():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    assert calculator.add("1,5") == 6

def test_multiple_numbers_return_sum():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    assert calculator.add("1,2,3") == 6

def test_newline_delimiters():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    assert calculator.add("1\n2,3") == 6

def test_custom_delimiter():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    assert calculator.add("//;\n1;2") == 3

def test_negative_numbers_throw_exception():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    with pytest.raises(ValueError, match="negative numbers not allowed: -2"):
        calculator.add("1,-2")

def test_multiple_negative_numbers_throw_exception():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    with pytest.raises(ValueError, match="negative numbers not allowed: -2,-3"):
        calculator.add("1,-2,-3")

def test_ignore_empty_numbers():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    assert calculator.add("1,,2") == 3
    assert calculator.add("1\n\n2") == 3

def test_invalid_number_throws_exception():
    from string_calculator import StringCalculator
    calculator = StringCalculator()
    with pytest.raises(ValueError, match="invalid number: a"):
        calculator.add("1,a,2")