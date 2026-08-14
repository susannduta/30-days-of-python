"""
Day 15: Python Error Types
30 Days of Python Course
"""

def demonstrate_syntax_error():
    """
    Demonstrates SyntaxError.
    Note: SyntaxError occurs during compilation before code execution.
    Invalid syntax: print 'hello world'
    Fix: Use parentheses around arguments in Python 3.
    """
    print("--- 1. SyntaxError ---")
    print("Code triggering error: print 'hello world'")
    print("Fixed code execution:")
    print("hello world")


def demonstrate_name_error():
    """Demonstrates NameError by referencing an undefined variable."""
    print("\n--- 2. NameError ---")
    try:
        print(age)  # age is not defined yet
    except NameError as e:
        print(f"Caught Error: {e}")
    
    # Fix: Define the variable first
    age = 25
    print(f"Fixed Output: {age}")


def demonstrate_index_error():
    """Demonstrates IndexError by accessing an out-of-range index."""
    print("\n--- 3. IndexError ---")
    numbers = [1, 2, 3, 4, 5]
    try:
        print(numbers[5])  # Valid indices are 0 to 4
    except IndexError as e:
        print(f"Caught Error: {e}")
    
    # Fix: Access a valid index
    print(f"Fixed Output: {numbers[4]}")


def demonstrate_module_not_found_error():
    """Demonstrates ModuleNotFoundError by importing a non-existent module."""
    print("\n--- 4. ModuleNotFoundError ---")
    try:
        import maths  # Typpo in module name
    except ModuleNotFoundError as e:
        print(f"Caught Error: {e}")
    
    # Fix: Import the correct module name
    import math
    print(f"Fixed Output: {math.__name__} imported successfully.")


def demonstrate_attribute_error():
    """Demonstrates AttributeError by accessing a non-existent module attribute."""
    print("\n--- 5. AttributeError ---")
    import math
    try:
        print(math.PI)  # Attribute is 'pi', not 'PI'
    except AttributeError as e:
        print(f"Caught Error: {e}")
    
    # Fix: Use lowercase 'pi'
    print(f"Fixed Output: {math.pi}")


def demonstrate_key_error():
    """Demonstrates KeyError by accessing a dictionary key that doesn't exist."""
    print("\n--- 6. KeyError ---")
    user = {'name': 'Asab', 'age': 250, 'country': 'Finland'}
    try:
        print(user['county'])  # Typo in key 'country'
    except KeyError as e:
        print(f"Caught Error: KeyError for key {e}")
    
    # Fix: Access the valid key name
    print(f"Fixed Output: {user['country']}")


def demonstrate_type_error():
    """Demonstrates TypeError when performing unsupported operations between types."""
    print("\n--- 7. TypeError ---")
    try:
        result = 4 + '3'  # Cannot add int and str
    except TypeError as e:
        print(f"Caught Error: {e}")
    
    # Fix: Convert string to integer or float
    print(f"Fixed Output (int conversion): {4 + int('3')}")
    print(f"Fixed Output (float conversion): {4 + float('3')}")


def demonstrate_import_error():
    """Demonstrates ImportError when trying to import a function that doesn't exist."""
    print("\n--- 8. ImportError ---")
    try:
        from math import power  # Function name is 'pow', not 'power'
    except ImportError as e:
        print(f"Caught Error: {e}")
    
    # Fix: Import 'pow' from math
    from math import pow
    print(f"Fixed Output: pow(2, 3) = {pow(2, 3)}")


def demonstrate_value_error():
    """Demonstrates ValueError when passing an invalid literal for conversion."""
    print("\n--- 9. ValueError ---")
    try:
        number = int('12a')  # '12a' cannot be converted to integer
    except ValueError as e:
        print(f"Caught Error: {e}")
    
    # Fix: Ensure string contains only numeric characters
    print(f"Fixed Output: {int('12')}")


def demonstrate_zero_division_error():
    """Demonstrates ZeroDivisionError when dividing by zero."""
    print("\n--- 10. ZeroDivisionError ---")
    try:
        result = 1 / 0
    except ZeroDivisionError as e:
        print(f"Caught Error: {e}")
    
    # Fix: Ensure non-zero denominator
    print(f"Fixed Output: 1 / 2 = {1 / 2}")

# MAIN EXECUTION

if __name__ == "__main__":
    print("=== DAY 15: PYTHON ERROR TYPES DEMONSTRATIONS ===\n")
    demonstrate_syntax_error()
    demonstrate_name_error()
    demonstrate_index_error()
    demonstrate_module_not_found_error()
    demonstrate_attribute_error()
    demonstrate_key_error()
    demonstrate_type_error()
    demonstrate_import_error()
    demonstrate_value_error()
    demonstrate_zero_division_error()
    print("\n All error demonstrations completed successfully!")