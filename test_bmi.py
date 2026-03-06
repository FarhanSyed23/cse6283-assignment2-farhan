# test_bmi.py
import pytest
from bmi_app import calculate_bmi, bmi_category


# -------------------------
# bmi_category() boundary tests (epsilon = 0.1)
# -------------------------

def test_underweight_just_below_18_5():
    assert bmi_category(18.4) == "Underweight"

def test_normal_at_18_5():
    assert bmi_category(18.5) == "Normal weight"

def test_normal_at_24_9():
    assert bmi_category(24.9) == "Normal weight"

def test_overweight_at_25_0():
    assert bmi_category(25.0) == "Overweight"

def test_overweight_at_29_9():
    assert bmi_category(29.9) == "Overweight"

def test_obese_at_30_0():
    assert bmi_category(30.0) == "Obese"


# -------------------------
# calculate_bmi() correctness tests
# -------------------------

def test_calculate_bmi_known_value():
    # Example: 5'10" (70 in), 154 lb -> BMI ~ 22.1
    # BMI = 703 * 154 / 70^2 = 703 * 154 / 4900 ≈ 22.1
    bmi = calculate_bmi(weight_lb=154, height_ft=5, height_in=10)
    assert bmi == 22.1


def test_calculate_bmi_rounds_to_1_decimal():
    bmi = calculate_bmi(weight_lb=153, height_ft=5, height_in=10)
    # Should be rounded to one decimal place
    assert isinstance(bmi, float)
    assert round(bmi, 1) == bmi


# -------------------------
# input validation tests
# -------------------------

@pytest.mark.parametrize("w,ft,inch", [
    (0, 5, 10),
    (-10, 5, 10),
])
def test_calculate_bmi_rejects_nonpositive_weight(w, ft, inch):
    with pytest.raises(ValueError):
        calculate_bmi(weight_lb=w, height_ft=ft, height_in=inch)


@pytest.mark.parametrize("w,ft,inch", [
    (150, 0, 0),
    (150, -5, 10),
    (150, 5, -1),
])
def test_calculate_bmi_rejects_invalid_height(w, ft, inch):
    with pytest.raises(ValueError):
        calculate_bmi(weight_lb=w, height_ft=ft, height_in=inch)