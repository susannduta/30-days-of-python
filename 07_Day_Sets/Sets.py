# Empty set
empty_set = set()
print("Empty set:", empty_set)

# Set with initial values
fruits = {"banana", "orange", "mango", "lemon"}
print("Fruits:", fruits)

print("Number of fruits:", len(fruits))

# Sets do not support indexing.
# We use a loop to access their items.

for fruit in fruits:
    print("Fruit:", fruit)

print("Is mango in fruits?", "mango" in fruits)
print("Is apple in fruits?", "apple" in fruits)

fruits.add("lime")
print("After adding lime:", fruits)

vegetables = ("tomato", "potato", "cabbage", "onion", "carrot")
fruits.update(vegetables)
print("After adding vegetables:", fruits)

fruits.remove("lime")
print("After removing lime:", fruits)

# discard() does not raise an error if the item does not exist
fruits.discard("apple")
print("After discarding apple:", fruits)

# pop() removes and returns an arbitrary item
removed_item = fruits.pop()
print("Removed item:", removed_item)
print("Set after pop:", fruits)

temporary_set = {"one", "two", "three"}
temporary_set.clear()
print("Cleared set:", temporary_set)

another_set = {"Python", "Java", "C++"}
del another_set

# The following would cause an error because the set was deleted:
# print(another_set)

fruit_list = [
    "banana",
    "orange",
    "mango",
    "lemon",
    "orange",
    "banana"
]

unique_fruits = set(fruit_list)

print("Original fruit list:", fruit_list)
print("Unique fruits:", unique_fruits)
print("Length of list:", len(fruit_list))
print("Length of set:", len(unique_fruits))

fruits = {"banana", "orange", "mango", "lemon"}
vegetables = {"tomato", "potato", "cabbage", "onion", "carrot"}

all_foods = fruits.union(vegetables)
print("All foods using union:", all_foods)

# Union using |
print("All foods using |:", fruits | vegetables)

fruit_collection = {"banana", "orange", "mango"}
vegetable_collection = {"tomato", "potato", "carrot"}

fruit_collection.update(vegetable_collection)
print("Updated collection:", fruit_collection)

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}

common_numbers = whole_numbers.intersection(even_numbers)
print("Common numbers:", common_numbers)

# Intersection using &
print("Common numbers using &:", whole_numbers & even_numbers)

# Another example
python = {"p", "y", "t", "h", "o", "n"}
dragon = {"d", "r", "a", "g", "o", "n"}

print("Common letters:", python.intersection(dragon))


print("Are even numbers a subset of whole numbers?",
      even_numbers.issubset(whole_numbers))

print("Are whole numbers a superset of even numbers?",
      whole_numbers.issuperset(even_numbers))

print("Whole numbers not in even numbers:",
      whole_numbers.difference(even_numbers))

print("Even numbers not in whole numbers:",
      even_numbers.difference(whole_numbers))

print("Python letters not in dragon:",
      python.difference(dragon))

print("Dragon letters not in Python:",
      dragon.difference(python))

# Difference using -
print("Python - Dragon:", python - dragon)

symmetric_result = python.symmetric_difference(dragon)

print("Symmetric difference:", symmetric_result)

# Symmetric difference using ^
print("Symmetric difference using ^:", python ^ dragon)

odd_numbers = {1, 3, 5, 7, 9}

print("Are even and odd numbers disjoint?",
      even_numbers.isdisjoint(odd_numbers))

print("Are Python and Dragon disjoint?",
      python.isdisjoint(dragon))

it_companies = {
    "Facebook",
    "Google",
    "Microsoft",
    "Apple",
    "IBM",
    "Oracle",
    "Amazon"
}

# 1. Find the length
print("Number of IT companies:", len(it_companies))

# 2. Add Twitter
it_companies.add("Twitter")
print("After adding Twitter:", it_companies)

# 3. Add multiple IT companies
new_companies = {"Netflix", "Adobe", "Intel"}
it_companies.update(new_companies)
print("After adding multiple companies:", it_companies)

# 4. Remove one company
it_companies.remove("IBM")
print("After removing IBM:", it_companies)

# 5. remove vs discard
# remove() raises KeyError if the item does not exist.
# discard() does not raise an error.

A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

# 1. Join A and B
print("Union of A and B:", A.union(B))

# 2. Intersection
print("Intersection of A and B:", A.intersection(B))

# 3. Is A a subset of B?
print("Is A a subset of B?", A.issubset(B))

# 4. Are A and B disjoint?
print("Are A and B disjoint?", A.isdisjoint(B))

# 5. Join A with B and B with A
print("A union B:", A | B)
print("B union A:", B | A)

# 6. Symmetric difference
print("Symmetric difference:", A.symmetric_difference(B))

# 7. Delete the sets completely
del A
del B


# 1. Convert ages to a set and compare lengths
age = [22, 19, 24, 25, 26, 24, 25, 24]

age_set = set(age)

print("Age list:", age)
print("Age set:", age_set)
print("Length of age list:", len(age))
print("Length of age set:", len(age_set))

if len(age) > len(age_set):
    print("The list is bigger because it contains duplicate values.")
elif len(age) == len(age_set):
    print("The list and set have the same length.")
else:
    print("The set is bigger.")

# 2. Data type comparison
print("""
String:
- Stores a sequence of characters.
- Example: "Python"
- Ordered and immutable.

List:
- Stores an ordered collection of items.
- Allows duplicate values.
- Mutable.
- Example: [1, 2, 3]

Tuple:
- Stores an ordered collection of items.
- Allows duplicate values.
- Immutable.
- Example: (1, 2, 3)

Set:
- Stores unique items.
- Unordered and unindexed.
- Mutable.
- Example: {1, 2, 3}
""")

# 3. Count unique words
sentence = "I am a teacher and I love to inspire and teach people."

words = sentence.split()
unique_words = set(words)

print("Words:", words)
print("Unique words:", unique_words)
print("Number of unique words:", len(unique_words))