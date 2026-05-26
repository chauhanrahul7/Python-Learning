d = {}
n = int(input("Enter number of pairs: "))

for i in range(n):
    k = input("Enter key: ")
    v = input("Enter value: ")
    d[k] = v

if len(d) == 0:
    print("Empty")
else:
    print(d)