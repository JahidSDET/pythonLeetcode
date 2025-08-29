#map function-
map(lambda x:x*2,[1,2,3,4,5])
print(list(map(lambda x:x*2,[1,2,3,4,5])))

def square(x):
    return x*x

print(list(map(square,[1,2,3,4,5])))

#lambda function with map
print(list(map(lambda x:x*x,[1,2,3,4,5])))
