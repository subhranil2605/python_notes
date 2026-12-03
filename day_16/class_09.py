# Class attributes vs instance attributes

# School rules -> uniform colour, start time
# Locker Number -> locker is the student's own property


class Student:
    school = "MGHS"  # class attribute: one copy, shared by all

    def __init__(self, student_id):
        self.student_id = student_id  # instance attribute: one per student


print(Student.school)

# rutuja = Student(student_id="ABC123")
# samruddhi = Student(student_id="ABC456")

# print(rutuja.student_id, rutuja.school)
# print(samruddhi.student_id, samruddhi.school)
