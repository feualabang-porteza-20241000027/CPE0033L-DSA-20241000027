"""
PSEUDOCODE FOR compute_refined_metric():
1. START
2. IF length of _data is equal to 0 THEN
3.     RETURN dictionary with average = 0.0 and maximum = None
4. END IF
5. SET total = 0
6. SET max_val = _data[0]
7. FOR each reading in _data DO
8.     total = total + reading
9.     IF reading > max_val THEN
10.        max_val = reading
11.    END IF
12. END FOR
13. SET avg_val = round(total / length of _data, 2)
14. RETURN {"average": avg_val, "maximum": max_val}
15. END
"""


class SensorNodeADT:
    """User-defined ADT representing a fixed-capacity sensor node for FEU Alabang CPE0033L."""

    def __init__(self, student_name: str, student_id: str, capacity: int = 7) -> None:
        self.student_name = student_name
        self.student_id = student_id
        self._capacity = capacity
        self._data: list[int | float] = []

    def initialize(self) -> None:
        """Resets internal storage _data to an empty state."""
        self._data.clear()

    def insert_record(self, value: int | float) -> bool:
        """Inserts a numeric sensor reading if capacity allows; handles overflow gracefully."""
        # Verified edge case: reject non-numeric inputs to preserve sum() definiteness
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            print(f"[Invalid Input] '{value}' is not a valid numeric sensor reading.")
            return False

        if len(self._data) < self._capacity:
            self._data.append(value)
            return True

        print(f"[Overflow] Cannot insert {value}: SensorNodeADT capacity ({self._capacity}) is full.")
        return False

    def compute_refined_metric(self) -> dict[str, float | int | None]:
        """Transforms raw stored readings into refined average and maximum metrics."""
        # Verified edge case: prevent ZeroDivisionError when _data is empty
        if not self._data:
            return {"average": 0.0, "maximum": None}

        total = 0
        max_val = self._data[0]
        for reading in self._data:
            total += reading
            if reading > max_val:
                max_val = reading

        avg_val = round(total / len(self._data), 2)
        return {"average": avg_val, "maximum": max_val}

    def display_all(self) -> None:
        """Displays student identity watermark, checksum, and stored elements."""
        checksum = sum(self._data) % 97
        print("=== FEU Alabang • CPE0033L SensorNodeADT Report ===")
        print(f"Student Name : {self.student_name}")
        print(f"Student ID   : {self.student_id}")
        print(f"Checksum     : {checksum}")
        print(f"Stored Data  : {self._data} ({len(self._data)}/{self._capacity} items)")