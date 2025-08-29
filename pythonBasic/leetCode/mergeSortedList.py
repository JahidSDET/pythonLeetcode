def mergeSortedList(lst1,lst2):
    lst1.extend(lst2)
    lst1.sort()
    return lst1

print(mergeSortedList([1,3,5],[2,4,6]))
    