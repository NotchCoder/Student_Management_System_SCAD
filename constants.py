

MIN_MARK: float = 0.0
MAX_MARK: float = 100.0  # Updated on feature branch

GRADE_THRESHOLDS: dict[str, float] = {
    "A": 85.0,
    "B": 70.0,
    "C": 55.0,
    "D": 50.0,
}
DEFAULT_FAIL_GRADE: str = "F"

ERR_INVALID_PAYLOAD: str = "Request must include 'name' and 'mark'."
ERR_INVALID_NAME: str = "Student name must be a non-empty string."
ERR_INVALID_MARK: str = f"Mark must be a number between {MIN_MARK} and {MAX_MARK}."
ERR_NOT_FOUND: str = "Student record not found."