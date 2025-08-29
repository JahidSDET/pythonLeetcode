def isElementUnique(numbers):
    
    newNumbers = []
    
    for num in numbers:
      if num in newNumbers:
          return False
      else:
        newNumbers.append(num)
    return True

    
     
     
print(isElementUnique([3,4,5,6,7,8,9,9]))
         