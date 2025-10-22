def calculate_factorial():
    
    n = int(input("Enter a positive integer: "))

    
    if n < 0:
        print("Factorial is not defined for negative numbers.")
        return

   
    factorial = 1

    
    for i in range(1, n + 1):
        factorial *= i

   
    print(f"The factorial of {n} is {factorial}")
calculate_factorial()
