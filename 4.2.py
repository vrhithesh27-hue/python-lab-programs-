n = int(input("enter n: "))
squers=[i*i for i in range(1,n+1)]
print("squers:.",squers)
data=[1,2,3,4,5,6,7,8,9,10]
evens=[x for x in data if x%2 ==0]
print("Evens:",evens)
odd_sq=[(x,x*x) for x in data if x%2 ==1]
print("odd with squers :",odd_sq)
matrix =[[1,2],[3,4],[5,6]]
flat=[num for row in matrix for num in row]
print("flattened :", flat)
labels=["even" if x%2 ==0 else "odd" for x in range (1,6)]
print("labels:", labels)
