num = int(input("Enter number: "))
temp = num
mul = 1

while temp > 0:
    digit = temp % 10
    mul = mul * digit
    temp = temp // 10

print("Result =", mul)