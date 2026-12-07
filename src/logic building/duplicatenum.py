from pydoc import visiblename


def duplicate(nums=None):
    if nums is None:
        nums =[]
    output=[]
    n = len(nums)
    visited= [False]*n
    for i in range(n):
        if visited[i]:
            continue
        count =1
        for j in range(i+1,n):
            if nums[i] == nums[j]:
                count+=1
                visited[j] =True
        if count>1:
            output.append(nums[i])
    return output

print(duplicate([1,2,2,3,4,5,4,4]))
