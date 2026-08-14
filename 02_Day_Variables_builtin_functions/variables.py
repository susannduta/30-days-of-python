
# Variables in Python

first_name = 'Susan'
last_name = 'Nduta'
country = 'Kenya'
city = 'Nairobi'
age = 20
is_married = False
skills = ['Statistical Inference', 'Excel', 'Database', 'R', 'Python']
person_info = {
    'firstname': 'Susan',
    'lastname': 'Nduta',
    'country': 'Kenya',
    'city': 'Nairobi'
}

# Printing the values stored in the variables

print('First name:', first_name)
print('First name length:', len(first_name))
print('Last name: ', last_name)
print('Last name length: ', len(last_name))
print('Country: ', country)
print('City: ', city)
print('Age: ', age)
print('Not Married: ', is_married)
print('Skills: ', skills)
print('Person information: ', person_info)

# Declaring multiple variables in one line

first_name, last_name, country, age, is_married = 'Susan', 'Nduta', 'Kenya', 20, False

print(first_name, last_name, country, age, is_married)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Not Married: ', is_married)
