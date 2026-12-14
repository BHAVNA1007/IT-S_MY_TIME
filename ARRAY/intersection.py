nums1 = [1, 2, 4, 6, 7]
nums2 = [2, 3, 5, 7, 9]

def inter_sec(nums1: list, nums2: list)-> int:
    set1 = set(nums1)
    set2 = set(nums2)

    result = set1.intersection(set2)

    return result
print(inter_sec(nums1, nums2))