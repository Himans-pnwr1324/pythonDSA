# POSITIONAL BASED ARGUMENT ==> passed as of function parameters or order wise
def net_salary(basic, allowance, deduction):
    net = basic  + allowance - deduction
    return net

x = net_salary(60000,15000,8000)

# KEYWARD BASED ARGUMENT ===> KEYWORD ARGUMENTS (Named Arguments) Arguments are passed with parameter names  Order does NOT matter - values are matched by name
# Must use the exact parameter names as defined in function, KEYWORD ARGUMENTS - ORDER DOES NOT MATTER Values are assigned based on parameter names, not position
y = net_salary(deduction = 8000, basic = 60000, allowance=15000)
print(f'The net salary of empolyee {x}\n')
print(f'The net salary of empolyee {y}')

