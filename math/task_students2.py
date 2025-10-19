# You are asked to test a function calculate_highest_score() that:
# finds the highest score from a list of student marks.


# Write pytest tests that use a fixture
# to provide a sample dataset of student grades.

# Your task is to:
# 1. Create a file grades.py with the function calculate_highest_score(marks).
# 2. Create test_grades.py where you:
#    - Define a fixture sample_grades that
#      returns a dictionary of student names and their marks.
#    - Write a single test function test_student_highest_scores(sample_grades)
#      that loops through the students
#      and checks that the calculated highest score matches the expected result.
#    - Ensure the test automatically works for all students, without writing separate test functions for each.
# 3. Add one student with an edge case: all marks are the same (e.g., [50, 50, 50]). Verify the function still returns 50.