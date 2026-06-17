s1 = {1,2,3,4,5}
s2 = {6,7,8,9,0}
s3 = list(zip(s1,s2))
print(s3)

list1 = [1,2,3,4,5]
list2 = [6,7,8,9,0]
for x,y in zip(list1,list2[::-1]):
    print(x,y)

stocks = [22,31,13,44,5]
prices = [28,18,5,30,27]
my_dict = {stocks : prices for stocks,prices in zip(stocks,prices)}
print(my_dict)