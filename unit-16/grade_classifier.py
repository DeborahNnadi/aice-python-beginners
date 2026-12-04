score = float(input("Enter your score: "))

if score >= 80:
    grade = "A"
elif score >= 60:
    grade = "B"
elif score >= 50:
    grade = "C"
elif score >= 40:
    grade = "D"
else:
    grade = "F"

print(f"FINAL GRADE: {grade}")

