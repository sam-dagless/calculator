"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

import re
from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Process one calculation and return its status, result and error code."""

    operation = operation.strip()
    a_text = a_text.strip()
    b_text = b_text.strip()

    # Check the operation first.
    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide
    }

    if operation not in operations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    # Check that both inputs are ordinary numbers.
    number_pattern = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"

    if not re.fullmatch(number_pattern, a_text):
        return ("ERROR", "", "INVALID_NUMBER")

    if not re.fullmatch(number_pattern, b_text):
        return ("ERROR", "", "INVALID_NUMBER")

    # Check the maximum of three decimal places.
    for value in (a_text, b_text):
        decimal_places = len(value.split(".")[1]) if "." in value else 0

        if decimal_places > 3:
            return ("ERROR", "", "INVALID_NUMBER")

    try:
        a = float(a_text)
        b = float(b_text)
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    # Check the permitted range.
    if not (-1000 <= a <= 1000) or not (-1000 <= b <= 1000):
        return ("ERROR", "", "INVALID_NUMBER")

    # Check division by zero after validating both numbers.
    if operation == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    # Perform the calculation using the imported functions.
    result = operations[operation](a, b)

    return ("OK", result, "")

