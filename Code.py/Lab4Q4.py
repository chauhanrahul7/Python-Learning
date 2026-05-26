num = input("Enter number: ")
sum_digits = sum(int(d) for d in num)

print("Call parents" if sum_digits > 60 else "Do not call")