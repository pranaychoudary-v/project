from db import connect_db
class Marks:
    def add_marks(self, student_id, s1, s2, s3):
        total = s1 + s2 + s3
        grade = self.generate_grade(total)
        db = connect_db()
        cursor = db.cursor()
        query = """INSERT INTO results 
                   (student_id, subject1, subject2, subject3, total, grade)
                   VALUES (%s, %s, %s, %s, %s, %s)"""
        cursor.execute(query, (student_id, s1, s2, s3, total, grade))
        db.commit()
        print("Marks Added Successfully")
    def generate_grade(self, total):
        avg = total / 3
        if avg >= 90:
            return 'A'
        elif avg >= 75:
            return 'B'
        elif avg >= 50:
            return 'C'
        else:
            return 'F'