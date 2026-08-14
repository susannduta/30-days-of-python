"""
Day 17: Exception Handling, Packing, Unpacking, Spreading, Enumerate, and Zip
30 Days of Python Course
"""

# LESSON EXAMPLES & DEMONSTRATIONS

# 1. Exception Handling Examples
def demonstrate_exception_handling():
    print("--- Exception Handling Demo ---")
    
    # Basic try-except
    try:
        result = 10 + '5'
    except TypeError as e:
        print(f"Caught expected error: {e}")

    # Full try-except-else-finally structure
    try:
        sample_input_year = "1990"
        calculated_age = 2026 - int(sample_input_year)
    except (TypeError, ValueError) as err:
        print(f"Error occurred during calculation: {err}")
    else:
        print(f"Calculated Age successfully: {calculated_age}")
    finally:
        print("Cleanup/Finally block executed.")


# 2. Packing and Unpacking Examples
def sum_of_five_nums(a, b, c, d, e):
    return a + b + c + d + e


def unpacking_person_info(name, country, city, age):
    return f"{name} lives in {country}, {city}. He is {age} years old."


def sum_all(*args):
    """Packs positional arguments into a tuple."""
    return sum(args)


def packing_person_info(**kwargs):
    """Packs keyword arguments into a dictionary."""
    return kwargs


# 3. Spreading, Enumerate, and Zip Examples
def demonstrate_utility_features():
    print("\n--- Spreading, Enumerate & Zip Demo ---")
    
    # Spreading (Unpacking into literals)
    lst_one = [1, 2, 3]
    lst_two = [4, 5, 6, 7]
    combined_lst = [0, *lst_one, *lst_two]
    print("Spreading Result:", combined_lst)

    # Enumerate
    sample_items = ['Finland', 'Sweden', 'Norway']
    print("Enumerate Iteration:")
    for idx, item in enumerate(sample_items):
        print(f"  Index {idx}: {item}")

    # Zip
    fruits = ['banana', 'orange', 'mango']
    vegetables = ['Tomato', 'Potato', 'Cabbage']
    zipped_produce = [{'fruit': f, 'veg': v} for f, v in zip(fruits, vegetables)]
    print("Zipped Produce List:", zipped_produce)


# EXERCISES: DAY 17

"""
Exercise Question:
names = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland', 'Estonia', 'Russia'].
Unpack the first five countries and store them in a variable nordic_countries, 
store Estonia and Russia in es, and ru respectively.
"""

names = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland', 'Estonia', 'Russia']

# Unpacking first 5 items into a list using * rest/extended unpacking, then es and ru
*nordic_countries, es, ru = names

