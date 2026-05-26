s = input("Enter a sentence: ")
v = []

for i in s:
    if i.lower() in "aeiou":
        v.append(i)

print(v)