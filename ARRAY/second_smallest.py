nums = [10, 40, 20, 90, 50]

def second_smallest(nums: list)->int:
    smallest = nums[0]

    for i in range(1, len(nums)):
        if nums[i] < smallest:
            smallest = nums[i]

    second_small = float('+inf')     
    for i in range(len(nums)):
        if nums[i] > smallest and nums[i] < second_small:
            second_small = nums[i]
    return second_small

print(second_smallest(nums))           