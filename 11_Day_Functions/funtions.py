"""
Day 11: Functions
30 Days of Python Course
"""

import math
from collections import Counter


# LESSON EXAMPLES

def generate_full_name(first_name='Susan', last_name='Nduta'):
    """Generates a full name with default parameters."""
    space = ' '
    return first_name + space + last_name


def add_two_numbers(num_one, num_two):
    """Calculates the sum of two numbers."""
    return num_one + num_two


def greetings(name='Susan'):
    """Returns a greeting message."""
    return f"{name}, welcome to Python for Everyone!"


def calculate_age(birth_year, current_year=2026):
    """Calculates age based on birth year and current year."""
    return current_year - birth_year


def weight_of_object(mass, gravity=9.81):
    """Calculates weight in Newtons given mass and gravity."""
    return f"{mass * gravity} N"


def sum_all_nums(*nums):
    """Calculates the sum of an arbitrary number of arguments."""
    total = 0
    for num in nums:
        total += num
    return total


def do_something(f, x):
    """Applies function f to argument x."""
    return f(x)


# EXERCISES: LEVEL 1
# 1. Add two numbers
def add_two_numbers_l1(num1, num2):
    return num1 + num2


# 2. Area of a circle
def area_of_circle(r):
    return math.pi * r * r


# 3. Add all numbers with type check
def add_all_nums(*args):
    total = 0
    for item in args:
        if not isinstance(item, (int, float)):
            return f"Error: Item '{item}' is not a valid number."
        total += item
    return total


# 4. Convert Celsius to Fahrenheit
def convert_celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# 5. Check season
def check_season(month):
    month = month.strip().capitalize()
    if month in ['September', 'October', 'November']:
        return 'Autumn'
    elif month in ['December', 'January', 'February']:
        return 'Winter'
    elif month in ['March', 'April', 'May']:
        return 'Spring'
    elif month in ['June', 'July', 'August']:
        return 'Summer'
    return 'Invalid month'


# 6. Calculate slope (y2 - y1) / (x2 - x1)
def calculate_slope(x1, y1, x2, y2):
    if x2 - x1 == 0:
        raise ValueError("Slope is undefined for vertical lines.")
    return (y2 - y1) / (x2 - x1)


# 7. Solve quadratic equation: ax² + bx + c = 0
def solve_quadratic_eqn(a, b, c):
    discriminant = b**2 - 4 * a * c
    if discriminant > 0:
        x1 = (-b + math.sqrt(discriminant)) / (2 * a)
        x2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return (x1, x2)
    elif discriminant == 0:
        x = -b / (2 * a)
        return (x,)
    else:
        real_part = -b / (2 * a)
        imag_part = math.sqrt(-discriminant) / (2 * a)
        return (f"{real_part} + {imag_part}i", f"{real_part} - {imag_part}i")


# 8. Print list elements
def print_list(lst):
    for item in lst:
        print(item)


# 9. Reverse list using loops
def reverse_list(arr):
    reversed_arr = []
    for i in range(len(arr) - 1, -1, -1):
        reversed_arr.append(arr[i])
    return reversed_arr


# 10. Capitalize list items
def capitalize_list_items(lst):
    return [str(item).capitalize() for item in lst]


# 11. Add item to list
def add_item(lst, item):
    new_list = lst.copy()
    new_list.append(item)
    return new_list


# 12. Remove item from list
def remove_item(lst, item):
    new_list = lst.copy()
    if item in new_list:
        new_list.remove(item)
    return new_list


# 13. Sum of numbers in range
def sum_of_numbers(n):
    return sum(range(1, n + 1))


# 14. Sum of odd numbers in range
def sum_of_odds(n):
    return sum(i for i in range(1, n + 1) if i % 2 != 0)


# 15. Sum of even numbers in range
def sum_of_even(n):
    return sum(i for i in range(1, n + 1) if i % 2 == 0)

# EXERCISES: LEVEL 2


# 1. Count evens and odds up to n
def evens_and_odds(n):
    evens = sum(1 for i in range(n + 1) if i % 2 == 0)
    odds = sum(1 for i in range(n + 1) if i % 2 != 0)
    return f"The number of odds are {odds}.\nThe number of evens are {evens}."


# 2. Factorial
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n in (0, 1):
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# 3. Check if empty
def is_empty(val):
    return not bool(val)


# 4. Statistical calculations for lists
def calculate_mean(lst):
    return sum(lst) / len(lst) if lst else 0


def calculate_median(lst):
    if not lst:
        return 0
    sorted_lst = sorted(lst)
    n = len(sorted_lst)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_lst[mid - 1] + sorted_lst[mid]) / 2
    return sorted_lst[mid]


def calculate_mode(lst):
    if not lst:
        return None
    counts = Counter(lst)
    max_count = max(counts.values())
    modes = [k for k, v in counts.items() if v == max_count]
    return modes if len(modes) > 1 else modes[0]


def calculate_range(lst):
    return max(lst) - min(lst) if lst else 0


def calculate_variance(lst):
    if len(lst) < 2:
        return 0
    mean = calculate_mean(lst)
    return sum((x - mean) ** 2 for x in lst) / len(lst)


def calculate_std(lst):
    return math.sqrt(calculate_variance(lst))


# 5. Greet function with default argument
def greet(name="Guest"):
    print(f"Hello, {name}!")


# 6. Show arbitrary named arguments
def show_args(**kwargs):
    formatted = ", ".join(f"{k}: {v}" for k, v in kwargs.items())
    print(f"Received: {formatted}")


# EXERCISES: LEVEL 3

# 1. Check if number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


# 2. Check if all items in list are unique
def check_unique(lst):
    return len(lst) == len(set(lst))


# 3. Check if all items in list are of the same data type
def check_same_type(lst):
    if not lst:
        return True
    first_type = type(lst[0])
    return all(isinstance(item, first_type) for item in lst)


# 4. Check if variable name is valid in Python
def is_valid_variable(var_name):
    return isinstance(var_name, str) and var_name.isidentifier()


# 5. Countries Data Functions
# Sample inline structure mimicking countries-data.py
countries_data = [
    {"name": "China", "population": 1439323776, "languages": ["Chinese"]},
    {"name": "India", "population": 1380004385, "languages": ["Hindi", "English"]},
    {"name": "USA", "population": 331002651, "languages": ["English", "Spanish"]},
    {"name": "Indonesia", "population": 273523615, "languages": ["Indonesian"]},
    {"name": "Pakistan", "population": 220892340, "languages": ["Urdu", "English"]},
    {"name": "Brazil", "population": 212559417, "languages": ["Portuguese"]},
    {"name": "Nigeria", "population": 206139589, "languages": ["English", "Hausa", "Yoruba", "Igbo"]},
    {"name": "Bangladesh", "population": 164689383, "languages": ["Bengali"]},
    {"name": "Russia", "population": 145934462, "languages": ["Russian"]},
    {"name": "Mexico", "population": 128932753, "languages": ["Spanish"]}
]


def most_spoken_languages(data=countries_data, limit=10):
    lang_counter = Counter()
    for country in data:
        lang_counter.update(country.get("languages", []))
    return lang_counter.most_common(limit)


def most_populated_countries(data=countries_data, limit=10):
    sorted_countries = sorted(data, key=lambda x: x.get("population", 0), reverse=True)
    return [
        {"country": c["name"], "population": c["population"]}
        for c in sorted_countries[:limit]
    ]

