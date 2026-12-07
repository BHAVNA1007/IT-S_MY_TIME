
arr = [10, 70, 50, 30, 90]

def large_e(arr:list) -> int:
    large = arr[0]

    for i in range(1, len(arr)):
        if arr[i] > large:
            large = arr[i]
            
    return large    
print(large_e(arr))










