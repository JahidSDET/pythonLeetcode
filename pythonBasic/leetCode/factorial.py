def factorial(num):
    if num < 0:
        return "Invalid input"
    elif num == 0 or num == 1:
        return 1
    else:
        return num * factorial(num - 1) 
    
factorial_of_5 = factorial(5)
print("Factorial of 5 is:", factorial_of_5)    