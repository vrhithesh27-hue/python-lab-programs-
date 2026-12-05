num=[5,-2,9,1,7]
print("abs(-12):",abs(-12))
print("round(3.14159):",round(3.14159,2))
print("min:",min(num),"\n Max:", max(num),"\n sum:",sum(num))
print("sorted:",sorted(num))
print("type(num):",type(num),"\n isinstance(num,list):",isinstance(num,list))
def area_of_rectangle(length,breadth):
    """return  area of rectanlge """
    return length*breadth
def greet(name,collage="scsvmv"):
    return f"welcome {name} to {collage}!"
def min_max(a,b,c):
    return min(a,b,c),max(a,b,c)
l=float(input("length:"))
b=float(input("breadth:"))
print("Area =", area_of_rectangle(l,b))
print("min_max(10,3,7):",min_max(10,3,7))
