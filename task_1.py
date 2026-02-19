number = []
total = 0
for i in range(5):
    n = int(input("Enter Number : "))
    
    number.append(n)

for num in number:
    total = total + num
average = total / len(number)

print(total, average)