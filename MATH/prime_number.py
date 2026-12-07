num = int(input("Enter a number: "))

if num <= 1:
    print("not prime")

else:
    for i in range(2, num):
        if num % i == 0:
            print("not prime")
            break
    else:
        print("prime")  






nums = [2, 4, 1, 5, 6, 9, 10]

prime_numbers = []

for num in nums:
    if num <= 1:
        continue
    for i in range(2, num):
        if num % i == 0:
           
            break
    else:
        prime_numbers.append(num)

print(prime_numbers)                

