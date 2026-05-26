d = {}
n = int(input("Enter number of pairs: "))

for i in range(n):
    k = input("Enter country: ")
    v = input("Enter language: ")
    d[k] = v

for k in sorted(d):
    print(k, "-", d[k])