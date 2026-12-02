from typing import Any
from constants import (
    DEFAULT_FAIL_GRADE,
    ERR_INVALID_MARK,
    ERR_INVALID_NAME,
    ERR_NOT_FOUND,
    GRADE_THRESHOLDS,
    MAX_MARK,
    MIN_MARK,
)

_students_db: list[dict[str, Any]] = []
_next_id: int = 1


def validate_student_data(name: Any, mark: Any) -> tuple[str, float]:
    """Validate and sanitize student name and mark inputs."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError(ERR_INVALID_NAME)

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError(ERR_INVALID_MARK)

    if not (MIN_MARK <= float(mark) <= MAX_MARK):
        raise ValueError(ERR_INVALID_MARK)

    return name.strip(), float(mark)


def calculate_grade(mark: float) -> str:
    """Compute the letter grade for a validated numeric mark."""
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError(ERR_INVALID_MARK)
    if not (MIN_MARK <= float(mark) <= MAX_MARK):
        raise ValueError(ERR_INVALID_MARK)

    for grade, threshold in GRADE_THRESHOLDS.items():
        if mark >= threshold:
            return grade
    return DEFAULT_FAIL_GRADE


def get_all_students() -> list[dict[str, Any]]:
    """Return all stored student records."""
    return _students_db


def create_student(name: Any, mark: Any) -> dict[str, Any]:
    """Create, store, and return a new student record."""
    global _next_id
    clean_name, clean_mark = validate_student_data(name, mark)

    record: dict[str, Any] = {
        "id": _next_id,
        "name": clean_name,
        "mark": clean_mark,
        "grade": calculate_grade(clean_mark),
    }
    _students_db.append(record)
    _next_id += 1
    return record


def update_student(student_id: int, name: Any, mark: Any) -> dict[str, Any]:
    """Update an existing student record by ID."""
    clean_name, clean_mark = validate_student_data(name, mark)

    for student in _students_db:
        if student["id"] == student_id:
            student["name"] = clean_name
            student["mark"] = clean_mark
            student["grade"] = calculate_grade(clean_mark)
            return student

    raise KeyError(ERR_NOT_FOUND)


def delete_student(student_id: int) -> bool:
    """Delete a student record by ID."""
    for index, student in enumerate(_students_db):
        if student["id"] == student_id:
            _students_db.pop(index)
            return True

    raise KeyError(ERR_NOT_FOUND)