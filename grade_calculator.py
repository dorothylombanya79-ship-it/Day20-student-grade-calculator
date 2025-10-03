

# Function to calculate average of grades
def calculate_average(grades):
    return sum(grades) / len(grades)

# Function to assign a letter grade
def assign_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# Function to print student report
def student_report(name, *grades):
    avg = calculate_average(grades)
    grade = assign_grade(avg)
    print(f"{name}: Grades = {grades}, Average = {avg:.2f}, Final Grade = {grade}")

# --- Collect grades for at least 3 students ---
print("===== 🎓 Student Grade Reports =====\n")

student_report("Agness", 85, 90, 88)
student_report("Henry", 70, 75, 80)
student_report("Rose", 95, 92, 96)
