n = int(input("Please enter the value of n here: "))

def cube(n):
    return n**3

def check(n):
    if n%3 == 0:
        return cube(n)
    else:
        return False

print(check(n))
