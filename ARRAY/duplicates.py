nums = [1, 2, 3, 2]

def dup(nums: list)-> bool:
    return len(nums) != len(set(nums))

print(dup(nums))
