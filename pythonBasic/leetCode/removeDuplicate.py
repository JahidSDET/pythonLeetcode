def removeDuplicate(numbers):
    newNumbers=[]
    
    for num in numbers:
        if num not in newNumbers:
            newNumbers.append(num)

    return newNumbers
print(removeDuplicate([1,2,3,4,5,1,2,3]))