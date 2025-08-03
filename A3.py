x = int(input("Please enter a value here: "))

def factorial(x):
    '''this is a program to find the factorial of an integer'''

    if x == 0 or x == 1:
        return 1
    else:
        return x*factorial(x-1)
    
print(factorial.__doc__)
print("The factorial of your value is ",factorial(x))
#print("The factorial of 100 is ",factorial(100))
