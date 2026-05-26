n = int(input("Enter number (<98): "))

for i in range(1, n):
    print("Pass" if i % 5 == 0 else i, end=" ")