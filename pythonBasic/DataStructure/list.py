numberList=[2,3,4,6,7,8,]

print(numberList)
print(type(numberList))

fruits=["apple","banana","mango","orange"]
print(fruits[1])  #banana
print(fruits[1:3]) #orange
fruits[1]="Watermelon"
print(fruits) #['apple', ['Watermelon'], 'mango', 'orange']
fruits.append("grapes")
print(fruits)
fruits.remove("Watermelon")
print(fruits)

numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers)
print(numbers[::-2]) #odd numbers    
evenNumbers=numbers[1::2]
print(evenNumbers)

#looping through list
for index,item in enumerate(fruits):
    print(index,item)
    
#list comprehension
squares=[x**2 for x in range(1,11)]
print(squares)

# LIST COMPREHENSION WITH IF CONDITION
evenSquares=[x**2 for x in range(1,11) if x%2==0]
print(evenSquares)

#NESTED LIST COMPREHENSION  
list1=[1,2,3]
list2=[A,B,C]

nestedList=[(x,y) for x in list1 for y in list2]
print(nestedList)   

# LIST COMPREHENSION WITH FuNCTION
words=["hello","world","python","is","awesome"]
lengths=[len(word) for word in words]
print(lengths)