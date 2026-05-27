donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    reason = []
    if donor_age < 18: reason.append("chưa đủ 18 tuổi")
    if donor_weight < 50: reason.append("cân nặng dưới 50kg")
    print(f"Result: NOT ELIGIBLE. Lý do: {', '.join(reason)}.")
