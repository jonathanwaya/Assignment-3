class NegativeNumberError(Exception): pass

def check_positive(n):
    if n < 0:
        raise NegativeNumberError("Negative number not allowed.")

try:
    check_positive(-5)
except NegativeNumberError as e:
    print(e)