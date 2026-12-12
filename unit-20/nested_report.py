esteemed_healthcare = {
        "cities" : {
            "port harcourt" : "headquaters",
            "Abuja" : "Branch1",
            "Lagos" : "border hq",
            },
        "countries" : {
            "Nigeria" : "distribution",
            "USA" : "production",
            "Ghana" : "equipment",
            "shipment" : 349,
            },
        "projects" : {
            "procurement" : "January",
            "production" : "March",
            "Exportation" : "July",
            "shipment" : 450,
            },
        }
total_shipment = 0

for healthcare,info in esteemed_healthcare.items():
    print(f"{esteemed_healthcare} : {info}")
    if "shipment" in info:
        total_shipment += info["shipment"]

print(f"Total Shipment : {total_shipment}")


