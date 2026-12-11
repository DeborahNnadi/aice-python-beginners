
#Cohort Analysis practice

students = [
        {"name": "Silver Omni", "score": 98},
        {"name": "Oliver Stone", "score": 67},
        {"name": "Yousef Imal", "score" : 65},
        {"name": "Timothy Tina", "score": 34},
        {"name": "Gina Moses", "score": 68},
        ]

total = 0
passed = 0

for student in students:
    name = student["name"]
    score = student["score"]
    total += score
    grade = "Pass" if score >= 50 else "Fail"
    if score >= 50:
        passed += 1
print(f"{name: <22} | {score:>3} | {grade}")

average = total / len(students)
failed = len(students) - passed

print(f"Passed : {passed}")
print(f"Failed : {failed}")
print(f"Average : {average}")


original = ["Silver Omni", "Oliver Stone", "Yousef Imal","Timothy Tina", "Gina Moses" ]
sorted_copy = sorted(original)
print(f"Original: {original}")
print(f"sorted: {sorted_copy}")


