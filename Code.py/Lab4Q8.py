num = int(input("Enter a number: "))
temp = num
n = len(str(num))
s = 0

for i in str(num):
    s += int(i) ** n

if s == num:
    print("Armstrong number")
else:
    print("Not Armstrong number")