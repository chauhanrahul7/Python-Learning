d = {}
n = int(input("Enter dictionary size: "))

for i in range(n):
    k = input("Enter key: ")
    v = input("Enter value: ")
    d[k] = v

for k in d:
    print(k, "-", d[k])