"""Faker data generation utilities."""

import random
from typing import Any

from faker import Faker


def parse_method_call(method_str: str) -> tuple[str, dict[str, str]]:
    """
    Parse a method call string into method name and parameters.

    Examples:
        "name" -> ("name", {})
        "numerify(text='###')" -> ("numerify", {"text": "###"})
        "ean(length=13)" -> ("ean", {"length": "13"})
        "numerify(text='AMD Ryzen % %%##X')" -> ("numerify", {"text": "AMD Ryzen % %%##X"})
    """
    if "(" not in method_str:
        return method_str.strip(), {}

    # Split method name and parameters
    method_name, params_str = method_str.split("(", 1)
    method_name = method_name.strip()

    # Remove closing parenthesis
    params_str = params_str.rstrip(")")

    # Parse parameters
    params = {}
    if params_str.strip():
        # Simple parameter parsing for key=value format
        # Handle quoted values
        current_key = None
        current_value = ""
        in_quotes = False
        quote_char = None
        i = 0

        while i < len(params_str):
            char = params_str[i]

            # Handle quotes
            if char in ('"', "'") and (i == 0 or params_str[i - 1] != "\\"):
                if not in_quotes:
                    in_quotes = True
                    quote_char = char
                elif char == quote_char:
                    in_quotes = False
                    quote_char = None
                i += 1
                continue

            # Handle key=value separator
            if char == "=" and not in_quotes and current_key is None:
                current_key = current_value.strip().lower()  # Keep key lowercase
                current_value = ""
                i += 1
                continue

            # Handle comma separator between parameters
            if char == "," and not in_quotes:
                if current_key:
                    params[current_key] = current_value.strip().strip("\"'")  # Keep value case
                current_key = None
                current_value = ""
                i += 1
                continue

            current_value += char
            i += 1

        # Add the last parameter
        if current_key:
            params[current_key] = current_value.strip().strip("\"'")  # Keep value case

    return method_name, params


def convert_param_value(value: str) -> Any:
    """
    Convert parameter string value to appropriate Python type.

    Examples:
        "13" -> 13 (int)
        "3.14" -> 3.14 (float)
        "True" -> True (bool)
        "hello" -> "hello" (str)
    """
    # Try integer
    try:
        return int(value)
    except ValueError:
        pass

    # Try float
    try:
        return float(value)
    except ValueError:
        pass

    # Try boolean
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False

    # Default to string
    return value


def generate_fake_data(*args: str) -> dict[str, Any]:
    """
    Generate fake data by calling Faker methods dynamically or selecting from custom data.

    Args:
        *args: Variable number of method names or custom data fields
               - Faker methods: "name", "email", "address" (calls faker.method())
               - Faker methods with parameters: "numerify(text='###')", "bothify(letters='???', digits='###')"
               - Custom data: "fieldname:[value1,value2,value3]" (randomly selects from list)

    Returns:
        dict with the requested fake data attributes as keys and generated values
    """
    fake = Faker()
    result = {}

    for arg in args:
        # Check if this is a custom data field (contains colon and brackets)
        if ":" in arg and "[" in arg and "]" in arg:
            # Parse custom data format: fieldname:[value1,value2,value3]
            arg_lower = arg.lower()
            field_name, data_part = arg_lower.split(":", 1)
            field_name = field_name.strip()

            # Extract values from brackets
            try:
                # Remove brackets and split by comma
                values_str = data_part.strip().strip("[]")
                values = [v.strip() for v in values_str.split(",")]

                # Randomly select one value
                result[field_name] = random.choice(values)
            except (ValueError, IndexError):
                result[field_name] = f"Error: Invalid custom data format for {field_name}"
        else:
            # Parse method call (could have parameters)
            try:
                method_name, params = parse_method_call(arg)

                # Get the method from Faker and call it
                method = getattr(fake, method_name.lower())

                if params:
                    # Convert parameter values to appropriate types
                    converted_params = {k: convert_param_value(v) for k, v in params.items()}
                    # Call with parameters
                    result[method_name.lower()] = method(**converted_params)
                else:
                    # Call without parameters
                    result[method_name.lower()] = method()
            except AttributeError:
                # If method doesn't exist, add an error message
                result[arg.lower()] = f"Error: faker.{arg.lower()}() not found"
            except TypeError as e:
                # If parameters are invalid
                result[arg.lower()] = f"Error: Invalid parameters for {arg.lower()}: {str(e)}"

    return result
