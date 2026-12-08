# Method Overloading = Same method name, DIFFERENT parameters (different number or types)
# Python doesn't support traditional method overloading because methods are stored in dictionaries and would overwrite each other.
# Instead, we use default parameters (c=None), *args, **kwargs, or type checking to achieve the same effect!

class Calculator:
    def add(self, a, b, c=0):  # ← c has default value 0
        """Add 2 or 3 numbers"""
        if c == 0:
            return a + b
        else:
            return a + b + c

calc = Calculator()

# Call with 2 arguments
print(calc.add(5, 3))      # 8 (c uses default 0)

# Call with 3 arguments
print(calc.add(5, 3, 2))   # 10 (c = 2)

# Both work! Same method, different number of arguments!