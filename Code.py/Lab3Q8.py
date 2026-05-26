rt_pcr = input("RT-PCR negative? (yes/no): ").lower()
vaccinated = input("Fully vaccinated? (yes/no): ").lower()
days = int(input("Enter duration of stay (days): "))

if rt_pcr == "yes" and vaccinated == "yes" and (1 < days <= 15):
    print("Visa Approved")
else:
    print("Visa Rejected")