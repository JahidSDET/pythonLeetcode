def maxDiffrence(lst):
    maxDifference = 0

    for i in range(len(lst) - 1):
        diff = abs(lst[i] - lst[i + 1])
        if diff > maxDifference:
            maxDifference = diff

    return maxDifference

print(maxDiffrence([2,8,3,10,7,4]))


    