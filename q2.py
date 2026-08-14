# q2.py

def subjects_of(student: str, grades: dict) -> set:
    """Returns a set of all subjects a given student takes."""
    return {subject for subject, students in grades.items() if student in students}

def takes_all(grades: dict) -> set:
    """Returns a set of students enrolled in every subject using set operations."""
    if not grades:
        return set()
    # Initialize with students in the first subject
    subject_iter = iter(grades.values())
    all_students = set(next(subject_iter).keys())
    # Intersect with students in all other subjects
    for student_dict in subject_iter:
        all_students &= set(student_dict.keys())
    return all_students

def student_average(grades: dict, student: str) -> float:
    """Calculates the average grade across a student's subjects, rounded to 2 decimals."""
    student_grades = [
        student_dict[student]
        for student_dict in grades.values()
        if student in student_dict
    ]
    if not student_grades:
        return 0.0
    return round(sum(student_grades) / len(student_grades), 2)

def honor_roll(grades: dict, limit: float = 1.5) -> list:
    """Returns an alphabetically sorted list of students whose average is <= limit."""
    # Find all unique students
    all_students = set()
    for student_dict in grades.values():
        all_students.update(student_dict.keys())
    
    # Filter by average <= limit
    qualifying = [
        student for student in all_students
        if student_average(grades, student) <= limit
    ]
    return sorted(qualifying)


# --- Demo Block ---
if __name__ == "__main__":
    grades = {
        "math": {"anna": 1.7, "ben": 2.3, "clara": 1.0},
        "physics": {"ben": 3.0, "clara": 1.3, "david": 2.0},
        "art": {"anna": 1.0, "david": 1.7},
    }

    print("Subjects of Ben:", subjects_of("ben", grades))
    print("Students taking all subjects:", takes_all(grades))
    print("Average grade of Clara:", student_average(grades, "clara"))
    print("Average grade of Unknown:", student_average(grades, "john"))
    print("Honor Roll (limit=1.5):", honor_roll(grades, limit=1.5))