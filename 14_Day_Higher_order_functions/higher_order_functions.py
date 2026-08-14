"""
Day 14: Higher Order Functions
30 Days of Python Course
"""

from functools import reduce
from collections import Counter


# LESSON EXAMPLES & DEMONSTRATIONS

# 1. Functions as Parameters & Return Values
def square(x):
    return x ** 2


def cube(x):
    return x ** 3


def absolute(x):
    return abs(x)


def higher_order_function(operation_type):
    """Returns a function based on the string operation_type."""
    if operation_type == 'square':
        return square
    elif operation_type == 'cube':
        return cube
    elif operation_type == 'absolute':
        return absolute


# 2. Python Closures
def add_ten():
    ten = 10
    def add(num):
        return num + ten
    return add


# 3. Python Decorators
def uppercase_decorator(function):
    def wrapper():
        func = function()
        return func.upper()
    return wrapper


def split_string_decorator(function):
    def wrapper():
        func = function()
        return func.split()
    return wrapper


@split_string_decorator
@uppercase_decorator
def greeting():
    return 'Welcome to Python'


# EXERCISES: LEVEL 1

"""
1. Difference between map, filter, and reduce:
   - map(func, iterable): Applies a function to each item of an iterable and returns a map object (iterator).
   - filter(func, iterable): Applies a boolean function to each item and returns an iterator containing only items that evaluated to True.
   - reduce(func, iterable): Repeatedly applies a binary function to cumulative pairs of items, reducing the iterable to a single cumulative value.

2. Difference between Higher Order Function, Closure, and Decorator:
   - Higher Order Function: Any function that takes another function as an argument, returns a function, or both.
   - Closure: A function that retains access to variables from its outer enclosing scope even after that outer function has finished executing.
   - Decorator: A design pattern and specific Python syntax (@decorator) that wraps another function to dynamically extend or alter its behavior.
"""

# Sample Datasets
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# 3. Call functions before map, filter, or reduce
def uppercase_call(item):
    return str(item).upper()


def is_positive_call(item):
    return item > 0


def sum_call(acc, item):
    return acc + item


# 4, 5, 6. Printing via loops (encapsulated for execution)
def print_elements():
    print("Countries:")
    for country in countries:
        print(f" - {country}")

    print("\nNames:")
    for name in names:
        print(f" - {name}")

    print("\nNumbers:")
    for num in numbers:
        print(f" - {num}")


# EXERCISES: LEVEL 2

# 1. Map: uppercase countries
countries_upper = list(map(lambda c: c.upper(), countries))

# 2. Map: square numbers
numbers_squared = list(map(lambda x: x ** 2, numbers))

# 3. Map: uppercase names
names_upper = list(map(lambda n: n.upper(), names))

# 4. Filter: countries containing 'land'
countries_with_land = list(filter(lambda c: 'land' in c.lower(), countries))

# 5. Filter: countries with exactly six characters
countries_six_chars = list(filter(lambda c: len(c) == 6, countries))

# 6. Filter: countries with six or more characters
countries_six_or_more = list(filter(lambda c: len(c) >= 6, countries))

# 7. Filter: countries starting with 'E'
countries_starting_with_e = list(filter(lambda c: c.startswith('E'), countries))

# 8. Chained iterators (Filter -> Map -> Reduce)
# Filters numbers > 3, squares them, then sums them up
chained_result = reduce(
    lambda acc, x: acc + x,
    map(lambda x: x ** 2, filter(lambda x: x > 3, numbers))
)


# 9. Function to extract only string items from a mixed list
def get_string_lists(lst):
    return list(filter(lambda item: isinstance(item, str), lst))


# 10. Reduce: Sum of numbers list
sum_of_numbers = reduce(lambda x, y: x + y, numbers)


# 11. Reduce: Sentence generator from countries
def format_countries_sentence(lst):
    if not lst:
        return ""
    if len(lst) == 1:
        return f"{lst[0]} is a north European country."
    
    formatted_body = reduce(lambda acc, val: f"{acc}, {val}", lst[:-1])
    return f"{formatted_body}, and {lst[-1]} are north European countries"


# Expanded dataset for general country operations
full_countries_list = [
    'Afghanistan', 'Albania', 'Algeria', 'Andorra', 'Angola', 'Antigua and Barbuda',
    'Argentina', 'Armenia', 'Australia', 'Austria', 'Azerbaijan', 'Bahamas', 'Bahrain',
    'Bangladesh', 'Barbados', 'Belarus', 'Belgium', 'Belize', 'Benin', 'Bhutan',
    'Bolivia', 'Bosnia and Herzegovina', 'Botswana', 'Brazil', 'Brunei', 'Bulgaria',
    'Burkina Faso', 'Burundi', 'Cambodia', 'Cameroon', 'Canada', 'Cape Verde',
    'Central African Republic', 'Chad', 'Chile', 'China', 'Colombia', 'Comoros',
    'Congo', 'Costa Rica', 'Croatia', 'Cuba', 'Cyprus', 'Czech Republic', 'Denmark',
    'Djibouti', 'Dominica', 'Dominican Republic', 'Ecuador', 'Egypt', 'El Salvador',
    'Equatorial Guinea', 'Eritrea', 'Estonia', 'Eswatini', 'Ethiopia', 'Fiji',
    'Finland', 'France', 'Gabon', 'Gambia', 'Georgia', 'Germany', 'Ghana', 'Greece',
    'Grenada', 'Guatemala', 'Guinea', 'Guinea-Bissau', 'Guyana', 'Haiti', 'Honduras',
    'Hungary', 'Iceland', 'India', 'Indonesia', 'Iran', 'Iraq', 'Ireland', 'Israel',
    'Italy', 'Jamaica', 'Japan', 'Jordan', 'Kazakhstan', 'Kenya', 'Kiribati', 'Korea',
    'Kuwait', 'Kyrgyzstan', 'Laos', 'Latvia', 'Lebanon', 'Lesotho', 'Liberia', 'Libya',
    'Liechtenstein', 'Lithuania', 'Luxembourg', 'Madagascar', 'Malawi', 'Malaysia',
    'Maldives', 'Mali', 'Malta', 'Marshall Islands', 'Mauritania', 'Mauritius',
    'Mexico', 'Micronesia', 'Moldova', 'Monaco', 'Mongolia', 'Montenegro', 'Morocco',
    'Mozambique', 'Myanmar', 'Namibia', 'Nauru', 'Nepal', 'Netherlands', 'New Zealand',
    'Nicaragua', 'Niger', 'Nigeria', 'Norway', 'Oman', 'Pakistan', 'Palau', 'Panama',
    'Papua New Guinea', 'Paraguay', 'Peru', 'Philippines', 'Poland', 'Portugal',
    'Qatar', 'Romania', 'Russia', 'Rwanda', 'Samoa', 'San Marino', 'Saudi Arabia',
    'Senegal', 'Serbia', 'Seychelles', 'Sierra Leone', 'Singapore', 'Slovakia',
    'Slovenia', 'Solomon Islands', 'Somalia', 'South Africa', 'Spain', 'Sri Lanka',
    'Sudan', 'Suriname', 'Sweden', 'Switzerland', 'Syria', 'Taiwan', 'Tajikistan',
    'Tanzania', 'Thailand', 'Togo', 'Tonga', 'Trinidad and Tobago', 'Tunisia', 'Turkey',
    'Turkmenistan', 'Tuvalu', 'Uganda', 'Ukraine', 'United Arab Emirates',
    'United Kingdom', 'United States', 'Uruguay', 'Uzbekistan', 'Vanuatu', 'Vatican City',
    'Venezuela', 'Vietnam', 'Yemen', 'Zambia', 'Zimbabwe'
]


# 12. Categorize countries by pattern
def categorize_countries(pattern, dataset=full_countries_list):
    return list(filter(lambda country: pattern.lower() in country.lower(), dataset))


# 13. Dictionary of starting letters and country counts
def count_starting_letters(dataset=full_countries_list):
    letters = map(lambda country: country[0].upper(), dataset)
    return dict(Counter(letters))


# 14. First ten countries
def get_first_ten_countries(dataset=full_countries_list):
    return dataset[:10]


# 15. Last ten countries
def get_last_ten_countries(dataset=full_countries_list):
    return dataset[-10:]


# EXERCISES: LEVEL 3
# Sample structure mimicking countries-data.py
countries_data = [
    {"name": "China", "capital": "Beijing", "population": 1439323776, "languages": ["Chinese"]},
    {"name": "India", "capital": "New Delhi", "population": 1380004385, "languages": ["Hindi", "English"]},
    {"name": "USA", "capital": "Washington, D.C.", "population": 331002651, "languages": ["English", "Spanish"]},
    {"name": "Indonesia", "capital": "Jakarta", "population": 273523615, "languages": ["Indonesian"]},
    {"name": "Pakistan", "capital": "Islamabad", "population": 220892340, "languages": ["Urdu", "English"]},
    {"name": "Brazil", "capital": "Brasília", "population": 212559417, "languages": ["Portuguese"]},
    {"name": "Nigeria", "capital": "Abuja", "population": 206139589, "languages": ["English", "Hausa", "Yoruba", "Igbo"]},
    {"name": "Bangladesh", "capital": "Dhaka", "population": 164689383, "languages": ["Bengali"]},
    {"name": "Russia", "capital": "Moscow", "population": 145934462, "languages": ["Russian"]},
    {"name": "Mexico", "capital": "Mexico City", "population": 128932753, "languages": ["Spanish"]}
]


# 1. Sort functions
def sort_countries_by_name(data=countries_data):
    return sorted(data, key=lambda x: x['name'])


def sort_countries_by_capital(data=countries_data):
    return sorted(data, key=lambda x: x['capital'])


def sort_countries_by_population(data=countries_data):
    return sorted(data, key=lambda x: x['population'], reverse=True)


# 2. Ten most spoken languages
def most_spoken_languages(data=countries_data, limit=10):
    lang_counter = Counter()
    for country in data:
        lang_counter.update(country.get('languages', []))
    return lang_counter.most_common(limit)


# 3. Ten most populated countries
def most_populated_countries(data=countries_data, limit=10):
    sorted_data = sort_countries_by_population(data)
    return [
        {"country": c["name"], "population": c["population"]}
        for c in sorted_data[:limit]
    ]

