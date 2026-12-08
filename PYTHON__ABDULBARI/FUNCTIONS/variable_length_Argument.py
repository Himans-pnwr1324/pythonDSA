# until we know we can only pass the argument as number of parameter are in the function but now we can pass as much as argument to the function
# this is called VARIABLE LENGTH ARGUMENT
# syntax
# def function_Name( *args ):
#         ..........
#         ..........
# point is the parameter name must start with --->>>> ' * ' Asterisk symbol before parameter name

def func( *args):
    print(args)
    print(type(args))

func() # even empty work
func(10)
func(20,30)
func(40,50,60)
func(70,80,90,100,110) # all are in the form of tuple
