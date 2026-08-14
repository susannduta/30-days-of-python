temperature = 28

if temperature > 25:
    print("It is a warm day.")


number = 7

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")


score = 76

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")

age = 21

print("You are an adult.") if age >= 18 else print("You are a minor.")

number = 12

if number > 0:
    if number % 2 == 0:
        print("The number is positive and even.")
    else:
        print("The number is positive and odd.")
elif number == 0:
    print("The number is zero.")
else:
    print("The number is negative.")

age = 22
has_id = True

if age >= 18 and has_id:
    print("Access granted.")
else:
    print("Access denied.")

username = "student"
access_level = 2

if username == "admin" or access_level >= 4:
    print("Administrator access granted.")
else:
    print("Standard access granted.")

# 1. Driving age
user_age = int(input("Enter your age: "))

if user_age >= 18:
    print("You are old enough to learn to drive.")
else:
    years_left = 18 - user_age
    print(f"You need {years_left} more years to learn to drive.")

# 2. Compare ages
my_age = 25
your_age = int(input("Enter your age: "))

if your_age > my_age:
    difference = your_age - my_age

    if difference == 1:
        print("You are 1 year older than me.")
    else:
        print(f"You are {difference} years older than me.")

elif your_age < my_age:
    difference = my_age - your_age

    if difference == 1:
        print("I am 1 year older than you.")
    else:
        print(f"I am {difference} years older than you.")

else:
    print("We are the same age.")

# 3. Compare two numbers
a = float(input("Enter number one: "))
b = float(input("Enter number two: "))

if a > b:
    print(f"{a:g} is greater than {b:g}")
elif a < b:
    print(f"{a:g} is smaller than {b:g}")
else:
    print(f"{a:g} is equal to {b:g}")

# 1. Student grading system
student_score = float(input("Enter the student's score: "))

if 90 <= student_score <= 100:
    print("Grade: A")
elif 80 <= student_score < 90:
    print("Grade: B")
elif 70 <= student_score < 80:
    print("Grade: C")
elif 60 <= student_score < 70:
    print("Grade: D")
elif 0 <= student_score < 60:
    print("Grade: F")
else:
    print("Invalid score.")

# 2. Determine the season
month = input("Enter a month: ").strip().capitalize()

if month in ["September", "October", "November"]:
    print("The season is Autumn.")
elif month in ["December", "January", "February"]:
    print("The season is Winter.")
elif month in ["March", "April", "May"]:
    print("The season is Spring.")
elif month in ["June", "July", "August"]:
    print("The season is Summer.")
else:
    print("Invalid month.")

# 3. Check whether a fruit exists
fruits = ["banana", "orange", "mango", "lemon"]

fruit = input("Enter a fruit: ").strip().lower()

if fruit in fruits:
    print("That fruit already exists in the list.")
else:
    fruits.append(fruit)
    print("Modified fruit list:", fruits)

person = {
    "first_name": "Susan",
    "last_name": "Nduta",
    "age": 20,
    "country": "Kenya",
    "is_married": False,
    "skills": ["Python", "React", "Node", "MongoDB", "SQL"],
    "address": {
        "street": "Roysambu",
        "zipcode": "00100"
    }
}

# Check if the person has a skills key and print the middle skill
if "skills" in person:
    skills = person["skills"]
    middle_index = len(skills) // 2

    if len(skills) % 2 == 1:
        print("Middle skill:", skills[middle_index])
    else:
        print("Middle skills:", skills[middle_index - 1:middle_index + 1])

# Check whether Python is one of the person's skills
if "skills" in person:
    print("Does the person know Python?", "Python" in person["skills"])

# Determine the person's developer role
skills = set(person.get("skills", []))

if skills.issuperset({"JavaScript", "React"}) and not (
    {"Node", "Python", "MongoDB"} & skills
):
    print("She is a front end developer.")
elif {"Node", "Python", "MongoDB"}.issubset(skills):
    print("She  is a backend developer.")
elif {"React", "Node", "MongoDB"}.issubset(skills):
    print("She  is a fullstack developer.")
else:
    print("Unknown title.")

# Check marital status and country
if person.get("is_married") and person.get("country") == "Kenya":
    print(
        f'{person["first_name"]} {person["last_name"]} '
        f'lives in Kenya. She  is married.'
    )
else:
    print(
        f'{person["first_name"]} {person["last_name"]} '
        f'does not meet the Kenya and married conditions.'
    )


# Comparison operators
x = 15

if x == 15:
    print("x is equal to 15.")

if x != 10:
    print("x is not equal to 10.")

if x >= 10:
    print("x is greater than or equal to 10.")

if x <= 20:
    print("x is less than or equal to 20.")

# Combining multiple logical conditions
exam_score = 82
attendance = 90

if exam_score >= 70 and attendance >= 80:
    print("The student qualifies for the program.")
else:
    print("The student does not qualify for the program.")

# Using not
is_raining = False

if not is_raining:
    print("You can go outside without an umbrella.")

print("\nDay 9 conditionals completed.")
