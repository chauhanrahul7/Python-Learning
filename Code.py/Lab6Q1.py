marks = list(map(int, input("Enter marks: ").split()))

print("Highest:", max(marks))
print("Lowest:", min(marks))
print("Average:", sum(marks)/len(marks))