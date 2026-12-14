import math
def divide(a,b):
     return a+b
def subract(a,b):
     return a-b
def multiply(a,b):
     return a*b
def divide(a,b):
     if(b==0):
        return "cannot divide by zero"
     return a/b
def power(a,b):
     return a**b
def squareroot(a):
     if(a<0):
          return "cannot find square root of negative number"
     return math.sqrt(a)   
def factorial(n):
     if(n<0):
          return "cannot find factorial of negative number"
     return math.factorial(n)
def gcd(a,b):
     return math.gcd(a,b)

    