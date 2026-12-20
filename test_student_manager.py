from student_manager import *


def test_filter_by_major():
    assert len(filter_by_major(STUDENTS, "Mathematics")) == 2


def test_unique_majors():
    assert unique_majors(STUDENTS) == {"Computer Science", "Mathematics", "Physics"}


def test_common_courses():
    a, b = get_student_by_id(STUDENTS, 1), get_student_by_id(STUDENTS, 5)
    assert common_courses(a, b) == {"CS101", "MATH101"}


def test_generators_are_lazy():
    gen = stream_honor_students(STUDENTS)
    assert next(gen) == "Amina Yusuf"
    assert hasattr(gen, "__next__")


def test_average_gpa():
    assert round(average_gpa(STUDENTS), 2) == 3.46
