nums = [20, 30, 10, 90, 40]

def smallest(nums: list)->int:

    smallest = nums[0]
    for i in range(1, len(nums)):
        if nums[i] < smallest:
            smallest = nums[i]

    return smallest

print(smallest(nums))         