class Rational:
    def __init__(self, p=1, q=1):
        self.p = p
        self.q = q

    def __add__(self, other):
        return Rational(
            self.p * other.q + self.q * other.p,
            self.q * other.q
        )

    def __str__(self):  # ← ADD THIS!
        return str(self.p) + '/' + str(self.q)


# Test it
r1 = Rational(2, 3)
r2 = Rational(2, 5)
result = r1 + r2

# WITHOUT __str__:
print(result.p, result.q)  # 16 15 (ugly)

# WITH __str__:
print(result)  # 16/15 (beautiful!)