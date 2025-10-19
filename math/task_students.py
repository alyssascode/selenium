# You are asked to test a function calculate_average() that
# computes the average of a list of student marks.

# Write pytest tests that use a fixture
# to provide a sample dataset of student grades.

# Your task is to:
# Create a file grades.py with the function:
# Create a file test_grades.py where you:
# Define a fixture sample_grades that returns a dictionary of student names and their marks.
# Write a test function test_student_averages(sample_grades)
# that loops through the students and checks that the calculated average matches the expected result.

# Make one test that automatically works for all students
# (Instead of writing separate test functions for Alice, Bob, and Charlie)

#+----------------
# Hint
#
# Create grades.py with the calculate_average() function.
# Create test_grades.py and import both pytest and calculate_average.
# Write the fixture sample_grades() to return the dictionary of marks.
# Inside the test function, create another dictionary of expected averages.
# Loop through the students from the fixture, call calculate_average(), and compare with expected.
#
