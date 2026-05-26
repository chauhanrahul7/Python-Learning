nums = input("Enter numbers separated by space: ").split()
t = tuple(map(int, nums))

p = 1
for i in t:
    p *= i

print("Original Tuple:", t)
print("Product:", p)