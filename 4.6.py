a={1,2,3,4,5}
b={4,5,6,7}
print("A:",a)
print("B:",b)
print("union :",a|b,"or",a.union(b))
print("intersection :",a&b,"or",a.intersection(b))
print("difference :",a-b,"or",a.difference(b))
print("symmetric_difference :",a^b,"or",a.symmetric_difference(b))
a.add(8)
print("after adding 8 \n set A:",a)
a.discard(2)
print("after discarding 2 from the set , set A:", a)
print( " A is issubset B?", a.issubset(b))
print( " A is issuperset {1 ,2}?", a.issuperset({1,2}))
