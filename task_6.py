from collections import Counter
number = [1,2,2,3,4,4,4,5]

c = Counter(number)

f = c.most_common(1)[0][0]

print(f)