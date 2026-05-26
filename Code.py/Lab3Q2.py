choice = input("Enter choice (c for circle, s for square): ")
if choice == "c":
    r = float(input("Enter Radius: "))
    area = 3.14 * r * r
    print("Area of circle =", round(area,2))
else :
    side = float(input("Enter Side: "))
    area = side * side
    print("Area of square =", round(area,2))