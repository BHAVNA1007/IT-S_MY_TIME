nums = [2, 3, 1, 0, 6]


def miss_num(nums: list)-> int:
     n = len(nums)

     ex_sum = n*(n+1) // 2
     ac_sum = sum(nums)

     return ex_sum - ac_sum
print(miss_num(nums))
