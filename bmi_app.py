# bmi_app.py

NORMAL_LOW = 18.5   # lower boundary of Normal weight
NORMAL_HIGH = 24.9
OVERWEIGHT_LOW = 25.0
OVERWEIGHT_HIGH = 29.9
OBESE_LOW = 30.0


def calculate_bmi(weight_lb: float, height_ft: int, height_in: float) -> float:

    if weight_lb is None or weight_lb <= 0:
        raise ValueError("Weight must be a positive number (lb).")

    if height_ft is None or height_ft < 0:
        raise ValueError("Height (feet) must be >= 0.")

    if height_in is None or height_in < 0:
        raise ValueError("Height (inches) must be >= 0.")

    total_inches = (height_ft * 12) + height_in
    if total_inches <= 0:
        raise ValueError("Total height must be > 0 inches.")

    bmi = 703.0 * float(weight_lb) / (float(total_inches) ** 2)
    return round(bmi, 1)


def bmi_category(bmi: float) -> str:

    if bmi < NORMAL_LOW:
        return "Underweight"
    if NORMAL_LOW <= bmi <= NORMAL_HIGH:
        return "Normal weight"
    if OVERWEIGHT_LOW <= bmi <= OVERWEIGHT_HIGH:
        return "Overweight"
    return "Obese"


def run_cli() -> None:
    print("BMI Calculator")
    print("--------------")

    try:
        ft = int(input("Enter height (feet): ").strip())
        inch = float(input("Enter height (inches): ").strip())
        weight = float(input("Enter weight (pounds): ").strip())

        bmi = calculate_bmi(weight_lb=weight, height_ft=ft, height_in=inch)
        category = bmi_category(bmi)

        print(f"\nBMI: {bmi:.1f}")
        print(f"Category: {category}")

    except ValueError as e:
        print(f"\nInput error: {e}")
    except Exception as e:
        print(f"\nUnexpected error: {e}")


if __name__ == "__main__":
    run_cli()