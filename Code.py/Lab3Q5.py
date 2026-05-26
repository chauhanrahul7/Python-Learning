x = int(input("Enter price of Pizza: "))
y = int(input("Enter price of Burger: "))
z = int(input("Enter price of Pasta: "))

largest = max(x,y,z)
lowest = min(x,y,z)

print("Largest price =", largest)
print("Lowest price =", lowest)