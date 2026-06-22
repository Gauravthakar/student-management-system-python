class Student:
    def __init__(self, stud_id, name, course, marks):
        self.stud_id = stud_id
        self.name = name
        self.course = course
        self.marks = marks

    def to_Dict(self):
       return {
            "id" : self.stud_id,
            "name" : self.name,
            "course" : self.course,
            "marks" : self.marks
        }