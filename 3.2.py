a = int(input("Enter a: "))
b = int(input("Enter b: "))

print("\nArithmetic Operators")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a // b =", a // b)
print("a % b =", a % b)
print("a ** b =", a ** b)

print("\nRelational Operators")
print("a > b  :", a > b)
print("a == b :", a == b)
print("a != b :", a != b)

print("\nLogical Operators")
print("a > 0 and b > 0 :", a > 0 and b > 0)
print("a > 0 or b < 0  :", a > 0 or b < 0)
print("not (a == b)    :", not (a == b))

print("\nBitwise Operators")
print("a & b =", a & b)
print("a | b =", a | b)
print("a ^ b =", a ^ b)
print("a << 1 =", a << 1)
print("a >> 1 =", a >> 1)

print("\nMembership Operators")
nums = [10, 20, 30, a, b]
print(a, "in nums?", a in nums)
print(99, "not in nums?", 99 not in nums)

x = a
x += b
print("\nAssignment: x += b =>", x)
