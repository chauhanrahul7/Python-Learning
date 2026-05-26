
n = int(input("Enter number of months: "))

base_salary = 23
month = 1
while month <= n:
    current_salary = base_salary * month
    print(f"Salary for month {month}: {current_salary} Rs")
    month += 1
