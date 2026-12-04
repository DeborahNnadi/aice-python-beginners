age = int(input("Enter your age: "))
gpa = float(input("Enter your gpa here: "))
own_laptop = input("Do you own a laptop? (yes/no). ").strip().lower()

age_eligible = age >= 18
gpa_eligible = gpa >= 3.0
own_device = own_laptop == "yes"

if not age_eligible:
    decision = "DECLINED"
    reason = "Applicant must be 18 years and above."
elif not gpa_eligible:
    decision = "DECLINED"
    reason = "Gpa does not meet criteria."
elif gpa >= 3.0 and age_eligible and own_device:
    decision = "ADMITTED"
    reason = " Meets admission criteria."
else:
    decision = "DISQUALIFIED"
    reason = "Did not meet up admission criteria."

print(f"DECISION: {decision}")
print(f"REASON: {reason}")


