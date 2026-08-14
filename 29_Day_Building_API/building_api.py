import os
from datetime import datetime
from flask import Flask, Response, request
import pymongo
from bson.objectid import ObjectId
from bson.json_util import dumps

app = Flask(__name__)

# Database Connection
MONGODB_URI = os.environ.get(
    'MONGODB_URI',
    'mongodb+srv://<username>:<password>@cluster0.mongodb.net/test?retryWrites=true&w=majority'
)
client = pymongo.MongoClient(MONGODB_URI)
db = client['thirty_days_of_python']
students_col = db['students']

# R - READ ALL STUDENTS (GET)
# Endpoint: GET /api/v1.0/students
@app.route('/api/v1.0/students', methods=['GET'])
def get_students():
    students = students_col.find()
    return Response(dumps(students), mimetype='application/json', status=200)

# R - READ SINGLE STUDENT BY ID (GET)
# Endpoint: GET /api/v1.0/students/<id>
@app.route('/api/v1.0/students/<id>', methods=['GET'])
def get_student(id):
    try:
        student = students_col.find_one({'_id': ObjectId(id)})
        if student:
            return Response(dumps(student), mimetype='application/json', status=200)
        return Response(dumps({'error': 'Student not found'}), mimetype='application/json', status=404)
    except Exception as e:
        return Response(dumps({'error': str(e)}), mimetype='application/json', status=400)

# C - CREATE STUDENT (POST)
# Endpoint: POST /api/v1.0/students
@app.route('/api/v1.0/students', methods=['POST'])
def create_student():
    try:
        # Accepts form-data or json
        data = request.form or request.get_json()
        
        name = data.get('name')
        country = data.get('country')
        city = data.get('city')
        birthyear = data.get('birthyear')
        bio = data.get('bio')
        
        skills = data.get('skills')
        if isinstance(skills, str):
            skills = [skill.strip() for skill in skills.split(',')]

        student = {
            'name': name,
            'country': country,
            'city': city,
            'birthyear': birthyear,
            'skills': skills,
            'bio': bio,
            'created_at': datetime.now()
        }

        result = students_col.insert_one(student)
        return Response(
            dumps({'message': 'Student created successfully', 'id': str(result.inserted_id)}),
            mimetype='application/json',
            status=201
        )
    except Exception as e:
        return Response(dumps({'error': str(e)}), mimetype='application/json', status=400)

# U - UPDATE STUDENT (PUT)
# Endpoint: PUT /api/v1.0/students/<id>
@app.route('/api/v1.0/students/<id>', methods=['PUT'])
def update_student(id):
    try:
        data = request.form or request.get_json()
        
        skills = data.get('skills')
        if isinstance(skills, str):
            skills = [skill.strip() for skill in skills.split(',')]

        updated_student = {
            'name': data.get('name'),
            'country': data.get('country'),
            'city': data.get('city'),
            'birthyear': data.get('birthyear'),
            'skills': skills,
            'bio': data.get('bio'),
            'updated_at': datetime.now()
        }

        query = {'_id': ObjectId(id)}
        update = {'$set': updated_student}

        result = students_col.update_one(query, update)

        if result.matched_count:
            return Response(
                dumps({'message': 'Student updated successfully'}),
                mimetype='application/json',
                status=200
            )
        return Response(dumps({'error': 'Student not found'}), mimetype='application/json', status=404)
    except Exception as e:
        return Response(dumps({'error': str(e)}), mimetype='application/json', status=400)

# D - DELETE STUDENT (DELETE)
# Endpoint: DELETE /api/v1.0/students/<id>
@app.route('/api/v1.0/students/<id>', methods=['DELETE'])
def delete_student(id):
    try:
        result = students_col.delete_one({'_id': ObjectId(id)})
        if result.deleted_count:
            return Response(
                dumps({'message': 'Student deleted successfully'}),
                mimetype='application/json',
                status=200
            )
        return Response(dumps({'error': 'Student not found'}), mimetype='application/json', status=404)
    except Exception as e:
        return Response(dumps({'error': str(e)}), mimetype='application/json', status=400)

# Application Runner
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)