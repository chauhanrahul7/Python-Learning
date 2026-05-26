s = input("Enter sentence: ").split()
d = {}

for w in s:
    d[w] = d.get(w, 0) + 1

print(d)