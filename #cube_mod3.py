#cube_mod3

def cube(n):
    return n**3

def mod_3(n):
    if n%3 == 0:
        return cube(n)
    else:
        return False 

n = int(input("Enter a number:"))

print(mod_3(n))
