dic={"Kalcata":"India","usa":"America","uk":"England"}
print(dic)
print(type(dic))    
print(len(dic))  #3
print(dic["Kalcata"])  #India   

for key in dic:
    print(key,dic[key])  #rum India
    
print(dic.get("Kalcata"))  #America  

dic["Dhaka"]="Bangladesh"  #adding new key value pair
print(dic)
print(dic.get("Dhaka"))  #Bangladesh

print(dic.keys())  # Get all keys
print(dic.values())  # Get all values
print(dic.items())  # Get all key-value pairs


print(dic)
dic1=dic.copy()  #copy dictionary

dic1["usa"]="America"
print(dic1)

#nested dictionary
nestedDic={
    "Kolkata": {"country": "India", "population": 14900000},
    "New York": {"country": "USA", "population": 8419000},
    "London": {"country": "UK", "population": 8982000}
}
print(nestedDic)    
print(nestedDic["Kolkata"]["population"])  #14900000

# create Strudents dictionary with student name,id,class,marks and iterate through it
students={
    "student1": {"id": 1, "class": "5th", "marks": 85},
    "student2": {"id": 2, "class": "6th", "marks": 90},
    "student3": {"id": 3, "class": "5th", "marks": 78}
}

for student, info in students.items():
    print(f"Name: {student}, ID: {info['id']}, Class: {info['class']}, Marks: {info['marks']}") 
    
numberList=[1,2,2,3,3,4,4,4,4,6,6,7,8,]    
frequentCount={}
for number in numberList:
    if number in frequentCount:
        frequentCount[number]+=1
    else:
        frequentCount[number]=1
print(frequentCount)  #{1: 1, 2: 2, 3: 2, 4: 4, 6: 2, 7: 1, 8: 1}        

#merge two dictionaries
dicA={"a":1,"b":2}      
dicB={"c":3,"d":4}
mergedDic={**dicA,**dicB}   
print(mergedDic)   # {'a': 1, 'b': 2, 'c': 3, 'd': 4}