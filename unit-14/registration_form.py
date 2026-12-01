full_name = input("What is your full  name? ").strip().title()
country = input("Enter your country: ").strip().title()
age = float(input("Enter your age: "))
gpa = float(input("GPA: "))

if gpa >=3.0:
    status = "ADMITTED"
else:
    status = "DISQUALIFIED"

print(f"CGPA: {gpa:.2f} / 4.0")
print(f"Status: {status}")
print(f"Welcome to AiCE, {full_name}!")

