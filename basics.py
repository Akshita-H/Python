"""Python practice - basics
Arithmetic operators, functions with default arguments, and strings.
"""

# ---------- Arithmetic operators ----------

var = 10
var += 1          # 11

print(var - 12)   # -1   subtraction
print(var / 12)   # 0.9166...  true division (always a float)
print(var // 12)  # 0    floor division (drops the remainder)
print(var % 12)   # 11   modulo (the remainder)
print(var ** 12)  # 3138428376721   power
print(var * 2)    # 22   multiplication


# ---------- Functions with default arguments ----------

def fun(num1=0, num2=1):
    """Add two numbers."""
    return num1 + num2


print(fun())        # 1   uses the defaults
print(fun(5, 11))   # 16


def squ(num5=5):
    """Square a number."""
    return num5 * num5


print(squ())        # 25


def sqr(number=1):
    """Square root, using the fact that x ** 0.5 == sqrt(x)."""
    return number ** (1 / 2)


print(sqr(4))       # 2.0
print(sqr(245))     # 15.652475842498529


def digit_count(n):
    """Count the digits in a number by converting it to a string first."""
    return len(str(n))


print(digit_count(12))       # 2
print(digit_count(6545463))  # 7


# ---------- Strings ----------

text = "This is my first text"

print(len(text))     # 21
print(text[-1])      # 't'   negative index counts from the end
print(text[10])      # ' '
print(text[11])      # 'f'

print(text + " another text")  # + joins strings
print("Sorry" * 3)             # * repeats a string


# ---------- Notes from mistakes worth keeping ----------
#
# def fun(num1=0, num2=1);   -> SyntaxError. A function header ends with ':' not ';'
#
# def squ(num3=2, num4=3):
#     return num3 * 2
#     return num4 * 2       -> the second return never runs. A function stops
#                              at the first return it reaches.
#
# len(123456789)            -> TypeError. len() needs something with items in it
#                              (a string, list, etc.), not a plain int.
#                              Use len(str(123456789)) instead.
#
# 10 ** 10 ** 10            -> hangs. Powers evaluate right to left, so this is
#                              10 ** (10 ** 10), a 10-billion-digit number.
