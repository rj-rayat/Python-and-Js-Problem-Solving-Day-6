number = []
for i in range(5):
    n = int(input("Enter your digit : "))
    number.append(n)


evenNumber  = []

for num in number:
    if (num % 2 == 0):
        evenNumber.append(num)

print(evenNumber)