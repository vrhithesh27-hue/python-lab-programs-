# Input and Output in Python
name = input("Enter Name: ")
reg = input("Enter Register Number: ")
m1 = float(input("Mark 1: "))
m2 = float(input("Mark 2: "))
m3 = float(input("Mark 3: "))

total = m1 + m2 + m3
average = total / 3

print("\n===== Student Report =====")
print("Name", name, sep=" : ")
print("Register No:", reg)
print(f"Marks      : {m1}, {m2}, {m3}")
print(f"Total      : {total}")
print(f"Average    : {average:.2f}")
print("Thank you!", end="\n*** End of Report ***\n")
