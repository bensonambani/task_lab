"""Student Data Management System.

Demonstrates lists, tuples, dicts, sets, list/dict/set comprehensions,
and generator expressions for storing, filtering, and processing student data.
"""

STUDENTS = [
    {"id": 1, "name": "Amina Yusuf", "major": "Computer Science", "gpa": 3.8,
     "courses": {"CS101", "CS102", "MATH101"}},
    {"id": 2, "name": "Brian Otieno", "major": "Mathematics", "gpa": 3.2,
     "courses": {"MATH101", "MATH201", "STAT101"}},
    {"id": 3, "name": "Chloe Mwangi", "major": "Computer Science", "gpa": 3.5,
     "courses": {"CS101", "CS201", "STAT101"}},
    {"id": 4, "name": "David Kamau", "major": "Physics", "gpa": 2.9,
     "courses": {"PHY101", "MATH101"}},
    {"id": 5, "name": "Esther Njeri", "major": "Mathematics", "gpa": 3.9,
     "courses": {"MATH101", "MATH201", "CS101"}},
]


def add_student(students, student_id, name, major, gpa, courses=()):
    """Add a new student (courses stored as a set)."""
    students.append({"id": student_id, "name": name, "major": major,
                     "gpa": gpa, "courses": set(courses)})
    return students


def get_student_by_id(students, student_id):
    """Look up a student using a dict comprehension index."""
    index = {s["id"]: s for s in students}
    return index.get(student_id)


def student_summaries(students):
    """List of immutable (name, major) tuples."""
    return [(s["name"], s["major"]) for s in students]


def filter_by_major(students, major):
    return [s for s in students if s["major"] == major]


def filter_by_min_gpa(students, min_gpa):
    return [s for s in students if s["gpa"] >= min_gpa]


def students_in_course(students, course):
    return [s["name"] for s in students if course in s["courses"]]


def gpa_by_name(students):
    """Dict comprehension: name -> GPA."""
    return {s["name"]: s["gpa"] for s in students}


def unique_majors(students):
    """Set comprehension: distinct majors."""
    return {s["major"] for s in students}


def students_per_major(students):
    """Dict comprehension: major -> student count."""
    return {m: sum(1 for s in students if s["major"] == m)
            for m in unique_majors(students)}


def all_completed_courses(students):
    """Set comprehension: every course taken by anyone."""
    return {c for s in students for c in s["courses"]}


def common_courses(student_a, student_b):
    """Intersection of two students' courses."""
    return student_a["courses"] & student_b["courses"]


def unique_courses(student_a, student_b):
    """Symmetric difference of two students' courses."""
    return student_a["courses"] ^ student_b["courses"]


def iter_gpas(students):
    """Generator expression: lazily yield GPAs."""
    return (s["gpa"] for s in students)


def average_gpa(students):
    """Average GPA computed lazily, with no intermediate list."""
    count = len(students)
    return sum(iter_gpas(students)) / count if count else 0.0


def stream_honor_students(students, threshold=3.5):
    """Generator of honor-roll names, efficient for large datasets."""
    return (s["name"] for s in students if s["gpa"] >= threshold)


def main():
    print("Summaries:", student_summaries(STUDENTS))
    print("Unique majors:", unique_majors(STUDENTS))
    print("All courses:", sorted(all_completed_courses(STUDENTS)))
    print("Students per major:", students_per_major(STUDENTS))
    print("Average GPA: %.2f" % average_gpa(STUDENTS))
    print("Honor roll:", list(stream_honor_students(STUDENTS)))


if __name__ == "__main__":
    main()
