from models.career import Career
from models.subject import Subject
from models.teacher import Teacher
from models.student import Student

class AcademyManagement:
    def __init__(self) -> None:
        self.courses: list['Career'] = []
        self.subjects: list['Subject'] = []
        self.teachers: list['Teacher'] = []
        self.students: list['Student'] = []

    def create_course(self, name:str, code:str) -> Career:
        new_course = Career(name, code)
        self.courses.append(new_course)
        return new_course