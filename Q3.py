while True:
    try:
        num = float(input("Enter a number: "))
        print(f"You entered: {num}")
        break
    except ValueError:
        print("Invalid number. Try again.")