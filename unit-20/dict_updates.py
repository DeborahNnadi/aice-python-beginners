scheme_of_work = {"course" : "Reproductive health", "semester" : 2, "unit" : 570}

print(f"Before : {scheme_of_work}")

scheme_of_work["Lecturer"] = "Mrs Eunice"
scheme_of_work["classroom"] = "Demonstration class"

scheme_of_work["Lecturer"] = "Mr Ben"

print(f"After : {scheme_of_work}")


scheme_of_work.pop("semester")

print("course" in scheme_of_work)

