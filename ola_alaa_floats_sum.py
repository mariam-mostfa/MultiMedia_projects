def sum_and_compare():
    # Ask the user to enter two floating numbers
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Calculate the sum
    total = num1 + num2

    # Display the total
    print(f"The total sum is: {total}")

    # Compare the total with 100
    if total > 100:
        print("The sum is greater than 100.")
    elif total == 100:
        print("The sum is exactly 100.")
    else:
        print("The sum is less than 100.")
sum_and_compare()