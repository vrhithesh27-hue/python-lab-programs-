lst=[1,2,2,3,3,3,4,]
unique=list(set(lst))
print("oringinal list",lst)
print( "unique list", unique)
s={10,20,30}
print("set -> tuple",tuple(s))
print("touple -> set ",set((10,20,30,)))
d={"a":1,"b":2,"C":3}
print("dict keys -> set",set(d))# by default ste methd converts dict as a set
print("set -> list",list(s))
fs=frozenset([1,2,2,3])
print("frozenset:",fs)
