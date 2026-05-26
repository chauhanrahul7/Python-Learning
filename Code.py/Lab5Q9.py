d = {}
n = int(input("Enter number of pairs: "))

for i in range(n):
    k = input("Enter key: ")
    v = int(input("Enter value: "))
    d[k] = v

p = 1
for i in d.values():
    p *= i

print("Product:", p)