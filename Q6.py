def divide_numbers(numerator, denominator):
    try:
        return numerator / denominator
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except TypeError:
        print("Invalid input type.")