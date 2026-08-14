# 1. Iterate 0 to 10 using for loop and while loop

print("\n--- Level 1, Exercise 1: 0 to 10 ---")

print("For loop:")
for number in range(11):
    print(number)

print("While loop:")
number = 0
while number <= 10:
    print(number)
    number += 1


# 2. Iterate 10 to 0 using for loop and while loop

print("\n--- Level 1, Exercise 2: 10 to 0 ---")

print("For loop:")
for number in range(10, -1, -1):
    print(number)

print("While loop:")
number = 10
while number >= 0:
    print(number)
    number -= 1


# 3. Print the triangle

print("\n--- Level 1, Exercise 3: Triangle ---")

for number in range(1, 8):
    print("#" * number)


# 4. Use nested loops to create an 8 x 8 pattern

print("\n--- Level 1, Exercise 4: 8 x 8 Pattern ---")

for row in range(8):
    for column in range(8):
        print("#", end=" ")
    print()


# 5. Print the square multiplication pattern

print("\n--- Level 1, Exercise 5: Squares ---")

for number in range(11):
    print(f"{number} x {number} = {number * number}")


# 6. Iterate through the list

print("\n--- Level 1, Exercise 6: Programming Languages ---")

languages = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']

for language in languages:
    print(language)


# 7. Print even numbers from 0 to 100

print("\n--- Level 1, Exercise 7: Even Numbers ---")

for number in range(101):
    if number % 2 == 0:
        print(number)


# 8. Print odd numbers from 0 to 100

print("\n--- Level 1, Exercise 8: Odd Numbers ---")

for number in range(101):
    if number % 2 != 0:
        print(number)


# LEVEL 2

# 1. Sum all numbers from 0 to 100

print("\n--- Level 2, Exercise 1: Sum of 0 to 100 ---")

total = 0

for number in range(101):
    total += number

print(f"The sum of all numbers is {total}.")


# 2. Sum all even and odd numbers from 0 to 100

print("\n--- Level 2, Exercise 2: Sum of Evens and Odds ---")

even_sum = 0
odd_sum = 0

for number in range(101):
    if number % 2 == 0:
        even_sum += number
    else:
        odd_sum += number

print(f"The sum of all evens is {even_sum}.")
print(f"The sum of all odds is {odd_sum}.")

# LEVEL 3

# 1. Extract countries containing the word "land"
#
# The official countries.py file contains a list called `countries`.
# The code below tries to import it from the data folder.

print("\n--- Level 3, Exercise 1: Countries containing 'land' ---")

try:
    from data.countries import countries

    land_countries = []

    for country in countries:
        if "land" in country.lower():
            land_countries.append(country)

    print("Countries containing 'land':")
    for country in land_countries:
        print(country)

except ImportError:
    print("Could not import data.countries.")
    print("Make sure countries.py is inside a folder named 'data'.")
    print("Expected structure:")
    print("  your_project/")
    print("      day10_exercises.py")
    print("      data/")
    print("          countries.py")


# 2. Reverse the fruit list using a loop

print("\n--- Level 3, Exercise 2: Reverse Fruit List ---")

fruits = ['banana', 'orange', 'mango', 'lemon']

reversed_fruits = []

for index in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[index])

print("Original list:", fruits)
print("Reversed list:", reversed_fruits)


# 3. Countries data
#
# The official countries-data.py file contains country dictionaries.
# Because the filename contains a hyphen, it cannot be imported normally
# using "from data.countries-data import countries_data".
#
# The code below loads the file dynamically.

print("\n--- Level 3, Exercise 3: Countries Data ---")

try:
    import importlib.util
    from pathlib import Path
    from collections import Counter

    data_file = Path("data") / "countries-data.py"

    if not data_file.exists():
        raise FileNotFoundError(
            "data/countries-data.py was not found."
        )

    spec = importlib.util.spec_from_file_location(
        "countries_data_module",
        data_file
    )

    countries_data_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(countries_data_module)

    countries_data = countries_data_module.countries_data

    # 3.1 Total number of unique languages
   
    languages = set()

    for country in countries_data:
        for language in country["languages"]:
            languages.add(language)

    print(f"Total number of unique languages: {len(languages)}")


    # 3.2 Ten most spoken languages

    language_counts = Counter()

    for country in countries_data:
        for language in country["languages"]:
            language_counts[language] += 1

    most_spoken_languages = language_counts.most_common(10)

    print("\nTen most spoken languages:")

    for rank, (language, count) in enumerate(most_spoken_languages, start=1):
        print(f"{rank}. {language}: {count} countries")


    # 3.3 Ten most populated countries
   

    sorted_countries = sorted(
        countries_data,
        key=lambda country: country["population"],
        reverse=True
    )

    top_10_populated = sorted_countries[:10]

    print("\nTen most populated countries:")

    for rank, country in enumerate(top_10_populated, start=1):
        print(
            f"{rank}. {country['name']}: "
            f"{country['population']:,}"
        )

except FileNotFoundError as error:
    print(error)
    print("Make sure countries-data.py is inside the data folder.")

except (ImportError, AttributeError, KeyError) as error:
    print("There was a problem reading countries-data.py:", error)

