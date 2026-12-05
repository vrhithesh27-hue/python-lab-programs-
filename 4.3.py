lst=[1,2,3,4,4,5]
print("list:",lst)
print("list+tuple:", tuple(lst))
print("lst+set:",set(lst))
pairs=[("a",1),("b",2),("c",3)]
print("list of pairs -> dict:", dict(pairs))
s="SCSVMV"
chars=list(s)
print("string-list",chars)
print("list->string","".join(chars))
d={"x":10,"y":20,"z":30}
print("dict keys -> list:",list(d.keys()))
print("dict values -> list:",list(d.values()))
print("dict items -> list :",list(d.items()))
