d1, d2, d3 = {}, {}, {}

n1 = int(input("Enter size of first dictionary: "))
for i in range(n1):
    k = input("Enter key: ")
    v = input("Enter value: ")
    d1[k] = v

n2 = int(input("Enter size of second dictionary: "))
for i in range(n2):
    k = input("Enter key: ")
    v = input("Enter value: ")
    d2[k] = v

n3 = int(input("Enter size of third dictionary: "))
for i in range(n3):
    k = input("Enter key: ")
    v = input("Enter value: ")
    d3[k] = v

d4 = {}
d4.update(d1)
d4.update(d2)
d4.update(d3)

for k in d4:
    print(k, "-", d4[k])