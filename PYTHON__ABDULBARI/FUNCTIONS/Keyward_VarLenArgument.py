# updating *args --->>> **kwargs --->>> In the form of dictionary so that way it is keyward argument
# here keyward are used and double asterisk used before parameter name
# And it can take any number of argument too but in keyward argument form only not positional arguments
def func2(**kwargs):
    print(type(kwargs))
    print(kwargs)

func2(name = 'himanshu', age  = 22, study = 'mca aids')

print()
def func3(**kwargs): # key - vale
    for k,v in kwargs.items():
        print(k,v, sep = ' : ')

func3(name = 'Ayushi', age = 22, study = 'medical')