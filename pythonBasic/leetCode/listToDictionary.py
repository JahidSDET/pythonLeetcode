def listToDic(list1,list2):
    newDic={}
    
    for i in range(len(list1)):
        newDic[list1[i]] = list2[i]

    return newDic


print(listToDic(['a','b','c'],['1','2','3']))   
