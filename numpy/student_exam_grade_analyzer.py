The Problem (Question):

You are building a grading tool for a professor who has 5 students and 4 exam scores (out of 100) for each student.
Using NumPy, write a Python program that:
1.Stores the scores in a 2D array (rows = students, columns = exams).
2.Calculates each student's average score and each exam's class average.
3.Curves the scores by adding a +5 bonus to every score in any exam where the class average is below 75, capping the maximum possible score at 100.
4.Identifies which student improved the most or earned the highest overall average after the curve.
5.Assigns a Pass/Fail status to each student (Pass = average of 70 or higher after the curve) without using loops for the condition.

import numpy as np

# 1. Exam scores for 5 students (rows) across 4 exams (cols)
scores = np.array([
    [82, 65, 90, 74],
    [55, 60, 68, 52],
    [91, 78, 88, 95],
    [70, 58, 72, 64],
    [88, 72, 85, 80]
], dtype=float)

# 2. Original averages
original_student_avg = np.mean(scores, axis=1)
exam_avg = np.mean(scores, axis=0)

# 3. Curve exams with a class average < 75 by adding +5 (cap at 100)
curve_bonus = np.where(exam_avg < 75, 5, 0)
curved_scores = np.clip(scores + curve_bonus, 0, 100)

# 4. New averages & top student after curving
new_student_avg = np.mean(curved_scores, axis=1)
top_student_idx = np.argmax(new_student_avg)

# 5. Pass / Fail status (Pass if average >= 70)
status = np.where(new_student_avg >= 70, "PASS", "FAIL")

# Display Results
print("=== Original Exam Averages ===")
print(np.round(exam_avg, 2))

print("\n=== Bonus Applied Per Exam ===")
print(curve_bonus)

print("\n=== Curved Scores (Capped at 100) ===")
print(curved_scores.astype(int))

print("\n=== Student Final Results ===")
for i in range(len(scores)):
    print(f"Student {i}: Old Avg = {original_student_avg[i]:.2f} | "
          f"New Avg = {new_student_avg[i]:.2f} | Status = {status[i]}")

print(f"\nTop Student: Student {top_student_idx} ({new_student_avg[top_student_idx]:.2f}%)")


Expected Output (How It Runs):
=== Original Exam Averages ===
[77.2 66.6 80.6 73. ]

=== Bonus Applied Per Exam ===
[0 5 0 5]

=== Curved Scores (Capped at 100) ===
[[ 82  70  90  79]
 [ 55  65  68  57]
 [ 91  83  88 100]
 [ 70  63  72  69]
 [ 88  77  85  85]]

=== Student Final Results ===
Student 0: Old Avg = 77.75 | New Avg = 80.25 | Status = PASS
Student 1: Old Avg = 58.75 | New Avg = 61.25 | Status = FAIL
Student 2: Old Avg = 88.00 | New Avg = 90.50 | Status = PASS
Student 3: Old Avg = 66.00 | New Avg = 68.50 | Status = FAIL
Student 4: Old Avg = 81.25 | New Avg = 83.75 | Status = PASS

Top Student: Student 2 (90.50%)
