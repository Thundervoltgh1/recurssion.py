def Fibonacci(n):
    if n==0 or n==1:
        return n
    else:
        return Fibonacci(n-1)+Fibonacci(n-2)
print(Fibonacci(7))

def Factorial(n):
    if n==1:
        return 1
    else:
        return n*Factorial(n-1)
print(Factorial(5))
def Sum(n):
    if n==1:
        return 1
    else:
        return n+Sum(n-1)
print(Sum(6))
def Power(a,b):#a to the power b
    if b==0:
        return 1
    if b==1:
        return a
    if b%2==0:
        hi=Power(a,b//2)
        return hi*hi
    else:
        hi=Power(a,b//2)
        return a*hi*hi
print(Power(2,9))