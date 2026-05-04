from db import connect_db
class Student:
    def add_student(self, name, age, course):
        db = connect_db()
        cursor = db.cursor()
        query = "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, age, course))
        db.commit()
        print("Student Added Successfully")
    def view_students(self):
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM students")
        for row in cursor.fetchall():
            print(row)
    def update_student(self, id, name):
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("UPDATE students SET name=%s WHERE id=%s", (name, id))
        db.commit()
        print("Updated Successfully")
    def delete_student(self, id):
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM students WHERE id=%s", (id,))
        db.commit()
        print("Deleted Successfully")
    def search_student(self, name):
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM students WHERE name LIKE %s", ('%' + name + '%',))
        for row in cursor.fetchall():
            print(row)