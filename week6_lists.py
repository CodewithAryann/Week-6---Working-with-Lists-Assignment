# Week 6 - Working with Lists Assignment
# IT 410 SP2026 VH1

# -----------------------------
# Requirement 1: Create list of courses taken (all lowercase)
# -----------------------------
courses_taken = ["it 101", "it 210", "it 220", "it 310", "it 330"]

# -----------------------------
# Requirement 2: Sort list and print with message (course in uppercase)
# -----------------------------
courses_taken.sort()
for course in courses_taken:
    print(f"I have taken {course.upper()} at Walsh College.")

# -----------------------------
# Requirement 3: Add upcoming courses, re-sort, and print
# -----------------------------
upcoming_courses = ["it 410", "it 420"]
courses_taken.extend(upcoming_courses)
courses_taken.sort()

print("\nThis is my course of study with upcoming courses added:")
for course in courses_taken:
    print(course)

# -----------------------------
# Requirement 4: Remove already taken courses and print removed courses
# -----------------------------
already_taken = ["it 101", "it 210", "it 220", "it 310", "it 330"]
print("\nI do not have to take these courses:")
for course in already_taken:
    courses_taken.remove(course)
    print(course)

# -----------------------------
# Requirement 5: Print courses left to take next term
# -----------------------------
print("\nI plan to take the following courses next term:")
for course in courses_taken:
    print(course)

# -----------------------------
# Requirement 6: Create list of numbers from 1 to 1000 divisible by 6
# -----------------------------
numbers_div_6 = [x for x in range(1, 1001) if x % 6 == 0]

# -----------------------------
# Requirement 7: Print first 20 numbers in the list
# -----------------------------
print("\nHere are twenty numbers divisible by 6:")
for num in numbers_div_6[:20]:
    print(num)

# -----------------------------
# Requirement 8: Calculate max number in the original large list
# -----------------------------
max_number = max(numbers_div_6)
print(f"\nThe maximum value in the list is: {max_number}")

# -----------------------------
# Requirement 9: Sum of values between 10th and 50th in the large list
# -----------------------------
# Note: Python uses 0-based indexing; 10th value is index 9, 50th value is index 49
sum_selected = sum(numbers_div_6[9:50])
print(f"\nHere is the sum of several values in the list: {sum_selected}")

# -----------------------------
# Requirement 10: Overwrite courses_taken with the original large list
# -----------------------------
courses_taken = numbers_div_6