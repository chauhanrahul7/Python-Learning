day = input("Enter day: ").lower()
vehicle = int(input("Enter vehicle number: "))

odd_days = ["monday", "wednesday", "friday", "sunday"]
even_days = ["tuesday", "thursday", "saturday"]

if (vehicle % 2 != 0 and day in odd_days) or (vehicle % 2 == 0 and day in even_days):
    print("Vehicle Allowed")
else:
    print("Vehicle Not Allowed")