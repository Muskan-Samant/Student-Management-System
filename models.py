import numpy as np

class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def analyze(self):
        arr = np.array(self.marks)

        return {
            "avg": float(np.mean(arr)),
            "max": int(np.max(arr)),
            "min": int(np.min(arr)),
            "grade": self.get_grade(np.mean(arr))
        }

    def get_grade(self, avg):
        if avg >= 90:
            return "A+"
        elif avg >= 75:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 40:
            return "C"
        else:
            return "F"
