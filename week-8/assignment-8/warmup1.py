while True:
    text = input("Enter a number: ")
    try:
        number = float(text)
    except ValueError:
        print("That's not a valid number. Try again.")
    else:
        print(f"You entered: {number}")
        break
