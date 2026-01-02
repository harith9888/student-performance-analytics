def analyze_student_performance(marks):
    total = 0
    fail_count = 0
    n = len(marks)

    for mark in marks:
        if mark < 50:
            fail_count += 1
        total += mark

    average = total / n

    if average < 60 or fail_count >= 2:
        status = "At-Risk"
    else:
        status = "Normal"

    return average, fail_count, status


# ---- Test the program ----
student_marks = [45, 72, 49, 80]

avg, fails, result = analyze_student_performance(student_marks)

print("Average:", avg)
print("Failed Modules:", fails)
print("Student Status:", result)
