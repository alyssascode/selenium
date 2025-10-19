import pytest
import math
from grades import calculate_average, calculate_highest_mark

@pytest.fixture()
def sample_grades():
    #dictionary
    return {
        "Jobs": [80, 90, 70],
        "Woz": [90, 92, 94],
        "Linus": [97, 98, 99],
        "Gates": [84, 74, 64]
    }

def testcase1_student_averages(sample_grades):
    expected = {
        "Jobs": 80,
        "Woz": 92,
        "Linus": 98,
        "Gates": 74
    }

    for name, marks in sample_grades.items():
        avg = calculate_average(marks)
        assert avg == expected[name], f"Assertion failed for {name}"


def testcase2_student_highest(sample_grades):
    expected = {
        "Jobs": 90,
        "Woz": 94,
        "Linus": 99,
        "Gates": 84
    }

    for name, marks in sample_grades.items():
        highest = calculate_highest_mark(marks)
        assert highest == expected[name], f"Assertion failed for {name}"


