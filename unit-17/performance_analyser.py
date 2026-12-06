#List of students scores.
scores = [85, 72, 45, 90, 60, 38, 78,55]

#Initialize variables.
total_score = 0
student_count = 0

#Loop through the scores
for score in scores:
    total_score += score
    student_count += 1

    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 40:
        grade = "D"
    else:
        grade = "F"

    print(f"Score: {score}, Grade: {grade}")

#Calculate average score

average = total_score / student_count

#Print summary
print("-------------------")
print("Total number of students:", student_count)
print("Average Score:", average)

