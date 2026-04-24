num = input("Enter a number: ")
length = len(num)

if length % 2 == 1:
    mid = int(num[length//2])
    res = mid
else:
    mid1 = int(num[length//2])
    mid2 = int(num[length//2 - 1])
    res = mid1 * mid2

print('Product of the middle digit(s) is: ', res)    

