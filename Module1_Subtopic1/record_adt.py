"""
PSEUDOCODE FOR compute_refined_metric():
1. START
2. IF length of _data is equal to 0 THEN
3.     RETURN dictionary with average = 0 and maximum = None
4. END IF
5. SET total = 0
6. SET max_val = _data[0]
7. FOR each reading in _data DO
8.     total = total + reading
9.     IF reading > max_val THEN
10.        max_val = reading
11.    END IF
12. END FOR
13. SET avg_val = total / length of _data
14. RETURN {"average": avg_val, "maximum": max_val}
15. END
"""

class SensorNodeADT:
    def __init__(self, student_name, student_id, capacity=7):
        self.student_name = student_name
        self.student_id = student_id
        self._capacity = capacity
        self._data = []

    def initialize(self):
        self._data = []

    def insert_record(self, value):
        if len(self._data) < self._capacity:
            self._data.append(value)
        else:
            print("Overflow Error: SensorNodeADT capacity reached.")

    def compute_refined_metric(self):
        if len(self._data) == 0:
            return {"average": 0, "maximum": None}
        total = 0
        max_val = self._data[0]
        for x in self._data:
            total += x
            if x > max_val:
                max_val = x
        return {"average": total / len(self._data), "maximum": max_val}

    def display_all(self):
        checksum = sum(self._data) % 97
        print("Student Name:", self.student_name)
        print("Student ID:", self.student_id)
        print("Checksum:", checksum)
        print("Stored Readings:", self._data)