def finddistance(blocks):
    left = 0
    right = 0
    maxHeight = blocks[right]
    maxDistance = 0
    while right < len(blocks):
        if blocks[right]>=maxHeight:
            maxHeight = blocks[right]
        else:
            maxDistance = max(maxDistance, right-left)
            while left<right and blocks[left]<maxHeight:
                left+=1
        right+=1
    maxDistance = max(maxDistance, right-left)
    return maxDistance



print(finddistance([2,6,8,5]))
print(finddistance([1,5,5,2,6]))
print(finddistance([9,5,3,2,6,1]))
print(finddistance([1,5,5,2,6,3,4,5,7,8,9,10]))
print(finddistance([1,5,5,2,1,3,4,5,7,8,9,10]))
print(finddistance([1,5,5,2,1,0,8,0,1,1,1,1,1,1,1,1,1,1]))
print(finddistance([1,3,4,3,2,4,5,1,6,7,8]))