number = []

for i in range(5):
    n = int(input("Numbers : "))
    number.append(n)

count = 0

for num in number:
    if (num % 2 == 0):
        count = count + 1
print("Even number counted", count, "Times")