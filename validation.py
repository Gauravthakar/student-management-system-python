def is_duplicate_id(students, stud_id):
    for student in students:
        if student['id'] == stud_id:
            return True
    
    return False


def validate_student_id(stud_id):
    return 100 <= stud_id <= 99999


def validate_name(name):
    return all(ch.isalpha() or ch.isspace() for ch in name)


def validate_course(course):
    allowed = "#+."

    return all(ch.isalpha() or ch.isspace() or ch in allowed for ch in course)


def validate_marks(marks):
    return 0 <= marks <= 100