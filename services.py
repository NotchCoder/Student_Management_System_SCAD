from typing import Any
from constants import (
    DEFAULT_FAIL_GRADE,
    ERR_INVALID_MARK,
    ERR_INVALID_NAME,
    GRADE_THRESHOLDS,
    MAX_MARK,
    MIN_MARK,
)

_students_db: list[dict[str, Any]] = []
_next_id: int = 1


def validate_student_data(name: Any, mark: Any) -> tuple[str, float]:
    """Validate and sanitize student name and mark inputs.

    Args:
        name: Raw name input from the request.
        mark: Raw mark input from the request.

    Returns:
        A tuple containing the cleaned name string and float mark.

    Raises:
        ValueError: If name is empty/non-string or mark is out of [0, 100].
    """
    if not isinstance(name, str) or not name.strip():
        raise ValueError(ERR_INVALID_NAME)

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError(ERR_INVALID_MARK)

    if not (MIN_MARK <= float(mark) <= MAX_MARK):
        raise ValueError(ERR_INVALID_MARK)

    return name.strip(), float(mark)


def calculate_grade(mark: float) -> str:
    """Compute the letter grade for a validated numeric mark.

    Args:
        mark: A numeric score between MIN_MARK and MAX_MARK.

    Returns:
        Letter grade ('A', 'B', 'C', 'D', or 'F').

    Raises:
        ValueError: If mark is outside the valid range or not a number.
    """
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError(ERR_INVALID_MARK)
    if not (MIN_MARK <= float(mark) <= MAX_MARK):
        raise ValueError(ERR_INVALID_MARK)

    for grade, threshold in GRADE_THRESHOLDS.items():
        if mark >= threshold:
            return grade
    return DEFAULT_FAIL_GRADE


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