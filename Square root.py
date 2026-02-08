#square root
number = float(input("Enter a number to find its square root: "))
if number < 0:
    print("Cannot compute the square root of a negative number.")
else:
    square_root = number ** 0.5
    print(f"The square root of {number} is: {square_root}")
print("Thank you for using the square root calculator.")