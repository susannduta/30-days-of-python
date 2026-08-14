# 30 Days of Python - Day 6: Tuples
# Tuples are ordered and immutable collections.


# Empty tuple
empty_tuple = ()
print("Empty tuple:", empty_tuple)

# Empty tuple using tuple()
another_empty_tuple = tuple()
print("Another empty tuple:", another_empty_tuple)

# Tuple with initial values
fruits = ("banana", "orange", "mango", "lemon")
print("Fruits:", fruits)


print("Number of fruits:", len(fruits))

# Positive indexing
first_fruit = fruits[0]
second_fruit = fruits[1]
last_fruit = fruits[len(fruits) - 1]

print("First fruit:", first_fruit)
print("Second fruit:", second_fruit)
print("Last fruit:", last_fruit)

# Negative indexing
print("First fruit using negative index:", fruits[-4])
print("Second fruit using negative index:", fruits[-3])
print("Last fruit using negative index:", fruits[-1])

all_fruits = fruits[0:4]
orange_mango = fruits[1:3]
orange_to_rest = fruits[1:]

print("All fruits:", all_fruits)
print("Orange and mango:", orange_mango)
print("Orange to the rest:", orange_to_rest)

# Negative slicing
all_fruits_negative = fruits[-4:]
orange_mango_negative = fruits[-3:-1]
orange_to_rest_negative = fruits[-3:]

print("All fruits using negative slicing:", all_fruits_negative)
print("Orange and mango using negative slicing:", orange_mango_negative)
print("Orange to the rest using negative slicing:", orange_to_rest_negative)

fruits_list = list(fruits)
fruits_list[0] = "apple"

print("Modified fruit list:", fruits_list)

fruits = tuple(fruits_list)
print("Modified fruit tuple:", fruits)

print("Is orange in fruits?", "orange" in fruits)
print("Is apple in fruits?", "apple" in fruits)

numbers = (10, 20, 10, 30, 10, 40)

print("How many times does 10 appear?", numbers.count(10))
print("Index of 30:", numbers.index(30))

vegetables = ("Tomato", "Potato", "Cabbage", "Onion", "Carrot")

fruits_and_vegetables = fruits + vegetables

print("Fruits and vegetables:", fruits_and_vegetables)

temporary_tuple = ("one", "two", "three")
print("Temporary tuple:", temporary_tuple)

del temporary_tuple

# The following would cause an error because the tuple was deleted:
# print(temporary_tuple)
# 1. Create an empty tuple
empty = ()
print("Exercise 1 - Empty tuple:", empty)

# 2. Create tuples containing imaginary brothers and sisters
brothers = ("Daniel", "Kevin", "Brian")
sisters = ("Alice", "Mary", "Grace")

print("Brothers:", brothers)
print("Sisters:", sisters)

# 3. Join brothers and sisters
siblings = brothers + sisters
print("Siblings:", siblings)

# 4. Count siblings
number_of_siblings = len(siblings)
print("Number of siblings:", number_of_siblings)

# 5. Add parents by converting the tuple to a list
family_members = list(siblings)
family_members.append("Father")
family_members.append("Mother")
family_members = tuple(family_members)

print("Family members:", family_members)


# 1. Unpack siblings and parents from family_members
# Here the first three are brothers, next three are sisters,
# and the final two are parents.

brother1, brother2, brother3, sister1, sister2, sister3, father, mother = family_members

print("Brothers:", brother1, brother2, brother3)
print("Sisters:", sister1, sister2, sister3)
print("Parents:", father, mother)

# 2. Create fruits, vegetables and animal products tuples
fruits = ("banana", "orange", "mango", "lemon")
vegetables = ("tomato", "potato", "cabbage", "onion")
animal_products = ("milk", "eggs", "cheese", "chicken")

food_stuff_tp = fruits + vegetables + animal_products

print("Food stuff tuple:", food_stuff_tp)

# 3. Change food_stuff_tp to a list
food_stuff_lt = list(food_stuff_tp)
print("Food stuff list:", food_stuff_lt)

# 4. Slice out the middle item or items
middle_index = len(food_stuff_lt) // 2

if len(food_stuff_lt) % 2 == 0:
    middle_items = food_stuff_lt[middle_index - 1:middle_index + 1]
else:
    middle_items = food_stuff_lt[middle_index]

print("Middle item(s):", middle_items)

# 5. Slice out the first three and last three items
first_three = food_stuff_lt[:3]
last_three = food_stuff_lt[-3:]

print("First three:", first_three)
print("Last three:", last_three)

# 6. Delete the food_stuff_tp tuple
del food_stuff_tp

# 7. Check Nordic countries
nordic_countries = ("Denmark", "Finland", "Iceland", "Norway", "Sweden")

print("Is Estonia a Nordic country?", "Estonia" in nordic_countries)
print("Is Iceland a Nordic country?", "Iceland" in nordic_countries)