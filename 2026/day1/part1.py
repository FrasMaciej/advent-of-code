import csv 
from datetime import datetime

input_d = {}
k = 3

with open('input.txt') as file:
    for line in file:
        val = int(line)
        if val not in input_d:
            input_d[val] = 1
        else:
            input_d[val] = input_d[val] + 1

frequency = [[] for i in range(len(input_d) + 1)]
for num, cnt in input_d.items():
    frequency[cnt].append(num)

missing_k = k
solution = 1
for i in range(len(frequency) - 1, 0, -1):
    if missing_k == 0:
        output = open("output1.txt", "a")
        output.write(str(datetime.now()) + ':\n')
        print(solution)
        output.write('Result: ' + str(solution) + '\n')
        output.close()
        exit()
    for num in frequency[i]:
        solution = solution * num
        missing_k -= 1