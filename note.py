def movezeroes(nums):
    index=0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[index] = nums[i]
            index += 1
    for i in range(index,len(nums)):
        nums[i] = 0

nums=list(map(int,input().split()))
movezeroes(nums)
print(nums)