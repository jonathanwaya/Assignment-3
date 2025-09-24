def classify_number(n):
    if n > 0: return "Positive"
    elif n < 0: return "Negative"
    else: return "Zero"

while True:
    try:
        num = int(input("Enter an integer: "))
        print(classify_number(num))
        break
    except ValueError:
        print("Invalid input. Please enter a valid integer.")