n = int(input("Enter the number of elements tro be displayed for the fibonacci series: "))
def fibonacci(n):
    if n == 1:
        print("0 1")
    elif n == 0:
        print("0")
    elif n < 0:
        print('Invalid Input')
        return
    else:
        a = 0
        b = 1
        print(a,end = " ")
        print(b,end = " ")
        for i in range(2,n):
            sum = a + b
            a = b
            b = sum
            print(sum, end = " ")
fibonacci(n)

# n = int(input("Enter the number upto which the fibonacci number should be displayed: "))
# def fibonacci(n):
#     if n == 1:
#         print("0 1")
#     elif n == 0:
#         print("0")
#     elif n < 0:
#         print('Invalid Input')
#         return
#     else:
#         a = 0
#         b = 1
#         print(a,end = " ")
#         print(b,end = " ")
#         count = 0
#         while count >= 0:
#             s = a + b
#             a = b
#             b = s
#             if s <= n:
#                 print(s, end = " ")
#             else:
#                 break
# fibonacci(n)