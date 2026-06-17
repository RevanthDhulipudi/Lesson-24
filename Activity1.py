number1 = [1,2,3,4,5]
number2 = [6,7,8,9,0]
result = map(lambda x,y : x+y,number1,number2)
print("Adittion of two lists")
number3 = list(result)
print(number3)

nums = [1,2,3,4,5]
def square(n):
    return n*n
result = map(square,nums)
square1 = list(result)
print("Square of numbers in the list",square1)
