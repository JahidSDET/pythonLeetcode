def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b

plus=add_numbers(5, 3)
minus=subtract_numbers(10, 4)
print("Addition:", plus)
print("Subtraction:", minus)


def greet(name="World"):
    return f"Hello, {name}!"

print(greet("Alice"))


def printnumbers(**keyValues):
    for number in keyValues.items() :
        print(number)

printnumbers(jack="1", jill="2", tom="3") 

def printnumbersPositional(*ar,**keyValues):
    for key,val in keyValues.items() :
        print(ar)
        print({key},{val})

printnumbersPositional("a","b","c",jack="1", jill="2", tom="3")

        