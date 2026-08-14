"""
Day 12: Modules
30 Days of Python Course
"""

import sys
import os
import math
import string
import random
import statistics
import datetime

# LESSON EXAMPLES & CUSTOM MODULE UTILITIES

def generate_full_name(firstname, lastname):
    """Example custom module function: generates full name."""
    return f"{firstname} {lastname}"


def sum_two_nums(num1, num2):
    """Example custom module function: sums two numbers."""
    return num1 + num2


# Demonstrating built-in module functions
def get_sys_info():
    """Returns basic system information using 'sys' module."""
    return {
        "python_version": sys.version.split()[0],
        "platform": sys.platform,
        "maxsize": sys.maxsize
    }


def get_math_constants():
    """Returns math constants using 'math' module."""
    return {
        "pi": math.pi,
        "e": math.e,
        "tau": math.tau,
        "inf": math.inf,
        "nan": math.nan
    }


# EXERCISES: LEVEL 1

# 1. Random user ID generator (6 characters/digits)
def random_user_id():
    """Generates a random 6-character user ID containing letters and numbers."""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(6))


# 2. User ID generator by specification
def user_id_gen_by_user(num_chars=6, num_ids=5):
    """
    Generates a specified number of random user IDs, 
    each with a specified length.
    """
    characters = string.ascii_letters + string.digits
    user_ids = []
    for _ in range(num_ids):
        uid = ''.join(random.choice(characters) for _ in range(num_chars))
        user_ids.append(uid)
    return user_ids


# 3. RGB color generator
def rgb_color_gen():
    """Generates a random RGB color string in format rgb(r,g,b)."""
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return f"rgb({r},{g},{b})"


# EXERCISES: LEVEL 2

# 1. Generate array of hexadecimal colors
def list_of_hexa_colors(count=1):
    """Generates an array of random hexadecimal color codes."""
    hex_digits = "0123456789abcdef"
    colors = []
    for _ in range(count):
        color = "#" + ''.join(random.choice(hex_digits) for _ in range(6))
        colors.append(color)
    return colors


# 2. Generate array of RGB colors
def list_of_rgb_colors(count=1):
    """Generates an array of random RGB color strings."""
    return [rgb_color_gen() for _ in range(count)]


# 3. Flexible color generator (Hexa or RGB)
def generate_colors(color_type='hexa', count=1):
    """
    Generates colors based on type ('hexa' or 'rgb') and quantity.
    Returns a single string if count is 1, else a list of strings.
    """
    color_type = color_type.lower()
    if color_type == 'hexa':
        colors = list_of_hexa_colors(count)
    elif color_type == 'rgb':
        colors = list_of_rgb_colors(count)
    else:
        raise ValueError("Invalid color_type. Choose 'hexa' or 'rgb'.")
    
    return colors[0] if count == 1 else colors

# EXERCISES: LEVEL 3

# 1. Shuffle list function
def shuffle_list(lst):
    """Returns a new list with elements shuffled randomly."""
    shuffled = lst.copy()
    random.shuffle(shuffled)
    return shuffled


# 2. Seven unique random numbers in range 0-9
def unique_random_numbers_7():
    """Returns a list of 7 unique random numbers from 0 to 9."""
    return random.sample(range(10), 7)

