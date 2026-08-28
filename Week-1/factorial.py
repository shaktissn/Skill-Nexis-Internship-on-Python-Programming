#n = int(input("Enter a number to find its factorial: "))
# def factorial(num):
#     fact = 1
#     for i in range (1,num+1):
#         fact *= i
#     return fact
# result = factorial(n)
# print(f"{n}! = {result}")


def factorial(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * factorial(n - 1)

n = int(input("Enter a number to find its factorial: "))
if n < 0:
    print("Invalid Input.")
else:
    fact = factorial(n)
    print("Factorial of ",n," is : ",fact)