numbers=[81,21,35,31,53,22,44,66,77,88]

for i in numbers:
    if i%2==0:
        print(f"{i} is even number")
    else:
        print(f"{i} is odd number")
        
        
for i in range(1,11):
    print(f"5 x {i} = {5*i}")

for i in range(21,1,-2):
    print(f"{i} is odd number")
    
str="jahid russel"  
for i in str:
    print(i)  
    
    
# while True:
#     name=input("Enter your name: ")
#     if name=="jahid":
#         print("Welcome jahid")
#         break
#     else:
#         print("Try again")    

count=0       
while count<5:
    print(count)
    count=count+1       
    
for i in range(5):
    for j in range(3):

        print(f"i={i} and j={j}")   
        

n=10
sum=0
count=1

while count<=n:
    sum=sum+count
    count=count+1
print(f"The sum of first {n} natural numbers is: {sum}")



for num in range(1,100):
    if num>1 :
        for i in range(2,num):
            if num%i==0:
                break
        else:
            print(num)