import pytest
from grades import calculate_average


@pytest.fixture
def sample_grades():
    print("\n[Setup] Creating sample grades...")
    grades = {
        "Alice": [80, 90, 70],
        "Bob": [60, 100, 85],
        "Charlie": [50, 50, 50]
    }

    yield grades


print("[Teardown] Finished using sample grades.")


def test_student_averages(sample_grades):
    expected = {"Alice": 80, "Bob": 81.67, "Charlie": 50}

    for name, marks in sample_grades.items():
        avg = round(calculate_average(marks), 2)
        assert avg == expected[name], f"Failed for {name}"