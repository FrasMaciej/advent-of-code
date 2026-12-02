import csv 
from datetime import datetime

map_seq = 'roygbvroygbv' # roygbvroygbvroygbv ...
cur_waypoint = 'r'

def dist_to_waypoint(next):
    if cur_waypoint == next:
        return 6
    cur_pos = map_seq.index(cur_waypoint)
    dist = 0
    while map_seq[cur_pos] != next:
        cur_pos += 1
        dist += 1
    return dist

with open('input.txt') as file:
    input = file.readline()

dist_result = 0
for c in input:
    dist_result += dist_to_waypoint(c)
    cur_waypoint = c

print(dist_result)

output = open("output1.txt", "a")
output.write(str(datetime.now()) + ':\n')
output.write('Result: ' + str(dist_result) + '\n')
output.close()