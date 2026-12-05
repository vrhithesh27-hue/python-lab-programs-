square=lambda x:x*x
add=lambda a,b:a+b
print("squares(6):",square(6))
print("add(4,5):",add(4,5))
nums=[1,2,3,4,5,6]
print(" squares via map :", list(map(lambda x:x*x,nums)))
print("Evens via filter :", list(filter(lambda x:x%2==0,nums)))
def factorial(n):
    if n<=1:
        return 1
    return n * factorial(n-1)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1)+fibonacci(n-2)
n=int(input("enter n :"))
print("factorial:",factorial(n))
print("Fibonacci series :",[fibonacci(i) for i in range(n)])
