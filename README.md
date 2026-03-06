# CSE 6283 – Assignment 2
## Test Driven Development and Boundary Testing

## Author

Name: Syed Mohammed Farhan  
Course: CSE 6283 – Software Testing and Quality Assurance

---

# Project Overview

This project implements a **Body Mass Index (BMI) calculator** using Python.
The application was developed following **Test Driven Development (TDD)** principles.

Unit tests were written using **pytest** before implementing the BMI functions.
The goal is to ensure that the program behaves correctly and that BMI category boundaries are properly validated.

The application runs as a **Command Line Interface (CLI)** where the user enters:

- height in feet
- height in inches
- weight in pounds

The program calculates BMI and prints the corresponding category.

---

# Files Included

### bmi_app.py
Main BMI calculator application.

This file contains:

- `calculate_bmi()` — Calculates BMI using the formula:
```

BMI = 703 × weight(lb) / height(inches)²
```

- `bmi_category()` — Determines the BMI category based on the BMI value.

- `run_cli()` — Runs the command line interface and prompts the user for input.

---

### test_bmi.py
Unit test suite written using **pytest**.

This file tests:

- Correct BMI calculation
- BMI rounding behavior
- BMI category boundaries
- Input validation (invalid height or weight)

The tests ensure that category transitions occur correctly at boundary values such as:

- 18.5
- 25.0
- 30.0

---

# Requirements

To run this project you need:

- Python 3.x
- pytest

---

# Installation

Open a terminal or command prompt and install pytest:
```

pip install pytest
```

Optional but recommended — create and activate a virtual environment:

**Windows:**
```

py -m venv .venv
.venv\Scripts\activate
pip install pytest
```

---

# How to Run Unit Tests

Navigate to the project directory and run:
```

pytest
```

If everything is correct, you should see output similar to:
```

13 passed in 0.02s
```

---

# How to Run the Application

Run the BMI calculator from the command line:
```

python bmi_app.py
```

Example interaction:
```

Enter height (feet): 5
Enter height (inches): 10
Enter weight (pounds): 144

BMI: 20.7
Category: Normal weight
```

---

# Boundary Testing

Boundary tests were written for the BMI classification thresholds:

| BMI Range | Category |
|-----------|----------|
| Below 18.5 | Underweight |
| 18.5 to 24.9 | Normal weight |
| 25.0 to 29.9 | Overweight |
| 30.0 and above | Obese |

These tests ensure that small boundary shifts or implementation errors are detected automatically by the test suite.

---

# License

This repository is provided for academic coursework for **CSE 6283**.
