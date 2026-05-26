s = input("Enter a string: ")
mid = len(s) // 2

res = s[:mid].lower() + s[mid:].upper()
print(res)