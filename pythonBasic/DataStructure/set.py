set1={1,3,4,5,3,"test"}
print(set1)
print(type(set1))
print(len(set1))
print(3 in set1)
set1.add(6)
print(set1)
set1.remove(3)
print(set1)
set2={7,8,9}
unionSet=set1.union(set2)
print(unionSet) 
set1.difference(set2)
print(set)
set1.symmetric_difference(set2)
print(set1)
  
text="it is testing a a unique words words"
words=text.split()
print(words)
uniqueWords=set(words)
print(uniqueWords)  

sentence = " ".join(uniqueWords)   # join set into a string
print(sentence)
