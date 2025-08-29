def mergeDict(dict1, dict2):
    merged = dict1.copy()
    merged.update(dict2)
    return merged

print(mergeDict({'a': 1, 'b': 2}, {'b': 3, 'c': 4}))