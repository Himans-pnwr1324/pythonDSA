n = int(input("Enter a number : "))
decimal = n
bin = 0
reverseBinary = 0

while n > 0:
    rem = n % 2
    bin = bin * 10 + rem
    n = n // 2

print("bin = ", bin)

#Reverse the binary
binary = str(bin)
print("\nAfter convert integer binary into string binary", binary)

binn = binary[::-1]
print(f"The decimal number {decimal}'s, Binary is {binn}")

# LOGIC PART 👇👇
'''
while bin > 0:
    val = bin % 10
    bin = bin // 10
    reverseBinary = reverseBinary * 10 + val

print(f"The decimal number {decimal}, Binary is {reverseBinary}")
'''