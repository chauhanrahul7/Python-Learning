def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

for i in range(start, end + 1):
    num = i
    s = 0
    while num > 0:
        digit = num % 10
        s += factorial(digit)
        num //= 10
    if s == i:
        print(i, end=" ")