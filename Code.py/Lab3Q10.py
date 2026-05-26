x = int(input("Pens from first shop: "))
y = int(input("Pens from second shop: "))

total = x + y

# Find minimum pens needed
if total % 5 == 0:
    z = 0
else:
    z = 5 - (total % 5)

print("Pens to buy from third shop =", z)