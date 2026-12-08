# normal function with parameter only
from dataclasses import asdict


def add(a,b,c):
    return a + b + c

print(add(10,20, 30))
#print(add(10,20)) -->>> will give error
# print(add(10)) -->>> will give error because functon need three argument and passing only one and two so mismatch in function and error

# make the function as default argument by passing parameter = 0 or make them default

def add1(a,b = 0,c = 0):
    return a + b + c

print(add1(a = 10,b = 20,c = 30))
#print(add(b = 10,c = 10,20)) # ERROR --->>> because two are keyward args + positional args error
print(add(10,b=10,c=20)) # this worked ------>>>>>> Positional arguments must come BEFORE keyword arguments
#print(add(10,x=10,y=20))  #Keyword arguments MUST use the EXACT parameter names defined in the function.


#The Rules for Mixing Argument Types --->>>> When mixing positional and keyword arguments, Python enforces these strict rules:
# Positional arguments must come BEFORE keyword arguments
# Each parameter can only be assigned once
# Keyword arguments must match parameter names


def additem(item, L=[]):
    L.append(item)
    return L

l1 = [1,2,3,4]
print(additem(5,l1))
print(l1)
print(additem(22)) # default empty and output = [22]
print(additem(33)) #[22, 33]
#L=[] should be empty each time, but it's NOT! Why does it remember [22]?
#The Answer: Default Arguments Are Created ONCE! --->>>> When Python reads your function definition, it creates the default value ONE TIME and reuses it forever!

print(additem(44,l1))
print(additem(44))