nums = input("Enter numbers separated by space: ").split()
t = tuple(map(int, nums))

s = 0
for i in t:
    s += i

print("Original Tuple:", t)
print("Sum:", s)