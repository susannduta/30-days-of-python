"""
Day 13: List Comprehension & Lambda Functions
30 Days of Python Course
"""

# LESSON EXAMPLES
# 1. String to list of characters
language = 'Python'
lst = [char for char in language]

# 2. Number lists and squares
numbers_0_to_10 = [i for i in range(11)]
squares = [i * i for i in range(11)]
number_tuples = [(i, i * i) for i in range(11)]

# 3. Filtering evens, odds, and positive evens
even_numbers = [i for i in range(21) if i % 2 == 0]
odd_numbers = [i for i in range(21) if i % 2 != 0]

sample_numbers = [-8, -7, -3, -1, 0, 1, 3, 4, 5, 7, 6, 8, 10]
positive_even_numbers = [i for i in sample_numbers if i % 2 == 0 and i > 0]

# 4. Flattening 2D array
list_of_lists_demo = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_demo = [num for row in list_of_lists_demo for num in row]

# 5. Lambda Functions
add_two_nums = lambda a, b: a + b
square = lambda x: x ** 2
cube = lambda x: x ** 3
multiple_variable = lambda a, b, c: a ** 2 - 3 * b + 4 * c

def power(x):
    return lambda n: x ** n


# EXERCISES: DAY 13

# 1. Filter negative numbers and zero using list comprehension
numbers_ex1 = [-4, -3, -2, -1, 0, 2, 4, 6]
filtered_numbers = [i for i in numbers_ex1 if i <= 0]


# 2. Flatten a list of lists of lists to a 1D list
list_of_lists_ex2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [num for row in list_of_lists_ex2 for num in row]


# 3. Create the table of powers tuple list
# Each tuple: (i, 1, i**1, i**2, i**3, i**4, i**5)
power_tuples = [(i, 1, i, i**2, i**3, i**4, i**5) for i in range(11)]


# 4. Flatten nested tuples of countries to list of formatted lists
# Output format: [['FINLAND', 'FIN', 'HELSINKI'], ...]
countries_ex4 = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
formatted_countries = [
    [country.upper(), country[:3].upper(), city.upper()]
    for sublist in countries_ex4
    for country, city in sublist
]


# 5. Change list of nested tuples to a list of dictionaries
# Output format: [{'country': 'FINLAND', 'city': 'HELSINKI'}, ...]
country_dicts = [
    {'country': country.upper(), 'city': city.upper()}
    for sublist in countries_ex4
    for country, city in sublist
]


# 6. Concatenate nested name tuples to full name strings
# Output format: ['Asabeneh Yetayeh', 'David Smith', ...]
names_ex6 = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
full_names = [
    f"{first} {last}"
    for sublist in names_ex6
    for first, last in sublist
]


# 7. Lambda function for linear equation: Slope (m) or Y-Intercept (c)
# Linear equation: y = m*x + c
# Calculates slope (m) given two points (x1, y1) and (x2, y2)
calculate_slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1) if (x2 - x1) != 0 else None

# Calculates y-intercept (c) given slope (m) and a point (x, y)
calculate_y_intercept = lambda m, x, y: y - (m * x)
