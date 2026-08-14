import pymongo
from bson.objectid import ObjectId

# 1. Connect to MongoDB Cluster
# Replace with your actual connection URI and credentials
MONGODB_URI = "mongodb+srv://<username>:<password>@cluster0.mongodb.net/test?retryWrites=true&w=majority"

client = pymongo.MongoClient(MONGODB_URI)

# Access database and collection
db = client["thirty_days_of_python"]
students_col = db["students"]

# C - CREATE (Insert Documents)
# Insert single document
single_student = {
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "age": 250,
}
students_col.insert_one(single_student)

# Insert multiple documents using insert_many()
multiple_students = [
    {"name": "David", "country": "UK", "city": "London", "age": 34},
    {"name": "John", "country": "Sweden", "city": "Stockholm", "age": 28},
    {"name": "Sami", "country": "Finland", "city": "Helsinki", "age": 25},
]
students_col.insert_many(multiple_students)
print("--- Initial Insertion Complete ---")

# R - READ (Query Documents)
# Find all documents, excluding '_id' field
print("\nAll Students (Name and Country only):")
for student in students_col.find({}, {"_id": 0, "name": 1, "country": 1}):
    print(student)

# Find with query ($gt modifier)
print("\nStudents older than 30:")
query_age = {"age": {"$gt": 30}}
for student in students_col.find(query_age):
    print(student)

# Sort results in descending order by age
print("\nStudents sorted by age (Descending):")
for student in students_col.find().sort("age", -1):
    print(student)
# U - UPDATE (Modify Documents)
# Correct Asabeneh's age using $set
update_query = {"name": "Asabeneh"}
new_values = {"$set": {"age": 38}}
students_col.update_one(update_query, new_values)

print("\nAfter updating Asabeneh's age:")
print(students_col.find_one({"name": "Asabeneh"}))

# D - DELETE (Remove Documents)
# Delete a single document
students_col.delete_one({"name": "John"})
print("\nJohn has been deleted.")

# Drop collection cleanup (optional)
# students_col.drop()