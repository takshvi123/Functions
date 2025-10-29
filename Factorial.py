def Factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * Factorial(n - 1)
num = int(input("Enter a number to find it's Factorial: "))
result = Factorial(num)
print(f"The factorial of {num} is {result}")
print("Thank you!")