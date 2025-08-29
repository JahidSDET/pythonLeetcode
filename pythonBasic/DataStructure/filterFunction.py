# filter function
print(list(filter(lambda x:x>2,[1,2,3,4,5])))

def is_even(x):
    return x%2==0

print(list(filter(is_even,[1,2,3,4,5])))

#lambda function with filter
print(list(filter(lambda x:x%2==0,[1,2,3,4,5])))
