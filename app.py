from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:admin@localhost:5432/school_db'

db = SQLAlchemy(app)

class students(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    grade = db.Column(db.Integer)

@app.route("/students", methods=["POST", "GET"] )
def add_student():
    if request.method == 'POST':
        request_data = request.get_json()
        student = students(
            id = request_data.get('id'),
            name = request_data.get('name'),
            age = request_data.get('age'),
            grade = request_data.get('grade')
        )
        db.session.add(student)
        db.session.commit()
        return f"Student {student.name} added to database"
    elif request.method == 'GET':
        student_list = students.query.all()
        return f"Student {student_list} are present"
