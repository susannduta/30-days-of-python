# Empty dictionary
empty_dict = {}
print("Empty dictionary:", empty_dict)

# Dictionary with values
student = {
    "first_name": "Alex",
    "last_name": "Mwangi",
    "age": 21,
    "country": "Kenya",
    "is_married": False,
    "skills": ["Python", "SQL", "Data Analysis"],
    "address": {
        "city": "Nairobi",
        "street": "Moi Avenue"
    }
}

print("Student:", student)

# ============================================================
# DICTIONARY LENGTH
# ============================================================

print("Number of key-value pairs:", len(student))

# ============================================================
# ACCESSING DICTIONARY ITEMS
# ============================================================

print("First name:", student["first_name"])
print("Country:", student["country"])
print("Skills:", student["skills"])
print("First skill:", student["skills"][0])
print("City:", student["address"]["city"])

# Using get() prevents an error if the key does not exist
print("Phone:", student.get("phone"))
print("Age:", student.get("age"))

# ============================================================
# ADDING ITEMS TO A DICTIONARY
# ============================================================

student["university"] = "University Student"
student["email"] = "alex@example.com"

print("After adding items:", student)

# ============================================================
# MODIFYING ITEMS
# ============================================================

student["age"] = 22
student["country"] = "Kenya"
student["skills"].append("Excel")

print("After modifying the student:", student)

# ============================================================
# CHECKING KEYS
# ============================================================

print("Is 'age' a key?", "age" in student)
print("Is 'phone' a key?", "phone" in student)

# ============================================================
# REMOVING KEY-VALUE PAIRS
# ============================================================

# pop() removes an item using its key
removed_email = student.pop("email")
print("Removed email:", removed_email)

# popitem() removes the last key-value pair
removed_item = student.popitem()
print("Removed item:", removed_item)

# Add an item again so the dictionary remains useful
student["email"] = "alex@example.com"

# del removes a specific key
del student["university"]

print("After removing items:", student)

# ============================================================
# DICTIONARY ITEMS
# ============================================================

print("Dictionary items:")
print(student.items())

# Convert items to a list
student_items = list(student.items())
print("Items as a list:", student_items)

# ============================================================
# CLEARING A DICTIONARY
# ============================================================

temporary_dict = {
    "name": "Temporary",
    "value": 100
}

temporary_dict.clear()
print("Cleared dictionary:", temporary_dict)

# ============================================================
# COPYING A DICTIONARY
# ============================================================

student_copy = student.copy()
print("Copied dictionary:", student_copy)

# Modify the copy
student_copy["age"] = 25

print("Original student age:", student["age"])
print("Copied student age:", student_copy["age"])

# ============================================================
# GETTING DICTIONARY KEYS
# ============================================================

keys = student.keys()

print("Dictionary keys:", keys)
print("Keys as a list:", list(keys))

# ============================================================
# GETTING DICTIONARY VALUES
# ============================================================

values = student.values()

print("Dictionary values:", values)
print("Values as a list:", list(values))

# ============================================================
# EXERCISES: DAY 8
# ============================================================

# 1. Create an empty dictionary called dog
dog = {}

# 2. Add name, color, breed, legs and age
dog["name"] = "Buddy"
dog["color"] = "Brown"
dog["breed"] = "German Shepherd"
dog["legs"] = 4
dog["age"] = 3

print("\nDog dictionary:", dog)

# 3. Create a student dictionary
student_exercise = {
    "first_name": "Amina",
    "last_name": "Kamau",
    "gender": "Female",
    "age": 20,
    "marital_status": "Single",
    "skills": ["Python", "Statistics"],
    "country": "Kenya",
    "city": "Nairobi",
    "address": {
        "street": "Kenyatta Avenue",
        "building": "12"
    }
}

print("Exercise student:", student_exercise)

# 4. Get the length
print("Student dictionary length:", len(student_exercise))

# 5. Get skills and check its data type
skills = student_exercise["skills"]

print("Skills:", skills)
print("Skills data type:", type(skills))
print("Is skills a list?", isinstance(skills, list))

# 6. Add one or two skills
student_exercise["skills"].append("SQL")
student_exercise["skills"].append("Excel")

print("Updated skills:", student_exercise["skills"])

# 7. Get dictionary keys as a list
student_keys = list(student_exercise.keys())
print("Student keys:", student_keys)

# 8. Get dictionary values as a list
student_values = list(student_exercise.values())
print("Student values:", student_values)

# 9. Change dictionary to a list of tuples
student_items = list(student_exercise.items())
print("Student as list of tuples:", student_items)

# 10. Delete one item
del student_exercise["marital_status"]
print("After deleting marital status:", student_exercise)

# 11. Delete one dictionary
del student_copy

# The following would cause an error because student_copy was deleted:
# print(student_copy)

print("\nDay 8 exercises completed.")