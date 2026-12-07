
num = int(input("Enter a number: "))
def perfectNumber(num):
    total = 0
    for i in range(1, num):
        if num % i == 0:
            total += i

    if total == num:
        return "perfect"
    else:
        return "not perfect"        

print(perfectNumber(num))









# if we have a list of numbers then
nums = [10, 6, 16, 28, 496]
per = []
for num in nums:
    total = 0
    for j in range(1, num):
        if num%j==0:
            total += j
    if total == num:
        per.append(num)
                 

print((per))