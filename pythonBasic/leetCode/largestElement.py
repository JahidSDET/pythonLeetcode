def largestElement(numbers):
    largestElement = numbers[0]
    for num in numbers:
        if num>largestElement:
            largestElement = num
    return largestElement
print(largestElement([1,2,3,4,5]))