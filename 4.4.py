t=(10,20,30,40)
print("tuple:",t)
print("t[0]",t[0],"\n t[1:4]=" , t[1:4])
print("cancat :",t+(50,60))
print("repeat :", t*2)
print("count(20)",t.count(20))
print("index(30)",t.index(30))
print("length=",len(t),"\n max:",max(t),"\n min:",min(t))
a,b,c=(1,2,3)
print("unpacked:", a,b,c,)
try:
    t[0]=99
except TypeError as e:
    print("immutability error:",e)
