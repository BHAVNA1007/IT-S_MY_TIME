

nums = [10, 20, 90, 60]

def second_largest(nums: list)->int:
    largest = nums[0]
    for i in range(1, len(nums)):
        if nums[i] > largest:
            largest = nums[i]

    second_largest = float('-inf')
    for i in range(len(nums)):
        if nums[i] < largest and nums[i] > second_largest:
            second_largest = nums[i]
    return second_largest

print(second_largest(nums))


    

