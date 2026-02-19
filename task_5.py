number =[1,2,2,3,4,4,5]

orginalNumber = []
for num in number:   
    if num not in orginalNumber:
        orginalNumber.append(num)

print(orginalNumber)