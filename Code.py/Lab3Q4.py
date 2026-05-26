months = int(input("Enter number of months: "))

if months >= 1 and months <= 2:
    charge = 2000
elif months >= 3 and months <= 9:
    charge = 1500
elif months >= 10 and months <= 12:
    charge = 1000
else:
    charge = 800

amount = charge * months
gst = amount * 0.05
total = amount + gst

print("Total amount with GST =", total)