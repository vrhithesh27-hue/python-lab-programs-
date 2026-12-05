lst = [10, 20, 30, 20, 40]
print("List:", lst)
print("Length:", len(lst))
print("Index 0:", lst[0], "| Slice [1:4]:", lst[1:4])

lst.append(50)
print("After append(50):", lst)
lst.extend([60, 70])
print("After extend:", lst)
lst.insert(1, 15)
print("After insert(1,15):", lst)

lst.remove(20)   # removes first 20
print("After remove(20):", lst)
print("pop():", lst.pop(), "List now:", lst)

lst.sort()
print("Sorted:", lst)
lst.reverse()
print("Reversed:", lst)
print("count(20):", lst.count(20))
print("index of 40:", lst.index(40))
