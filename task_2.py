number = []

for i in range(5):
    n = int(input("Input Number : "))
    number.append(n)

maximum = number[0]

for num in number:
    if num > maximum:
        maximum = num

print(maximum)