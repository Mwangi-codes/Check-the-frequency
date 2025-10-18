dict1 = {'Codingal': 2, 'is': 2, 'the': 2, 'best': 2, 'for': 2, 'coding': 1}

print('The original dictionary is:', str(dict1))

K = 2
res = 0

for key in dict1:
    if dict1[key] == K:
        res = res + 1
        
print("The frequency of K is", str(res))