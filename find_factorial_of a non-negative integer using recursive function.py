#to find the factorial of a non-negative number using recursive function
def factorial(x):
    if x==1 or x==0:
        return 1
    return x*factorial(x-1)

n= int(input("Enter the number whose factorial you want to find: "))
if n<0:
    print("The number is negative. Please try again and give a non-negative number.")
else:
    print("Factorial: ", factorial(n))
    