try:
    rows = int(input("Enter the number of rows: "))
    if rows <= 0:
        print("Please enter a positive integer.")
    else:
        for i in range(1, rows + 1):
            print(" " * (rows - i), end="")
            print("*" * i)
except ValueError:
    print("Invalid input! Please enter an integer.")