n = int(input("Enter number for table: "))
print("Multiplication Table:")
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

num = int(input("\nEnter number to sum digits: "))
temp, s = num, 0
while temp > 0:
    s += temp % 10
    temp //= 10
print("Sum of digits =", s)

print("\nPattern:")
rows = int(input("Rows: "))
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

print("\nbreak / continue demo (1 to 10):")
for i in range(1, 11):
    if i == 5:
        continue   # skip 5
    if i == 9:
        break      # stop at 9
    print(i, end=" ")
print()
