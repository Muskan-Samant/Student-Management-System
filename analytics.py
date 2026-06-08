import numpy as np
from database import get_all_students

def get_stats():
    data = get_all_students()

    if not data:
        return None

    avgs = []

    for _, _, marks in data:
        m = list(map(int, marks.split(",")))
        avgs.append(np.mean(m))

    return {
        "class_avg": float(np.mean(avgs)),
        "max_avg": float(np.max(avgs)),
        "min_avg": float(np.min(avgs)),
        "total_students": len(data)
    }
