import csv 
from datetime import datetime

map_seq = 'roygbvroygbv'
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
available_waypoints = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}

for c in input:
    available_waypoints[c] += 1

for key in list(available_waypoints):
    if available_waypoints[key] == 0:
        del available_waypoints[key]
    

def max_dist_to_next_waypoint():
    global cur_waypoint
    dist_to_considered_waypoint = 0
    next_waypoint = ''

    if cur_waypoint in available_waypoints.keys():
        dist_to_considered_waypoint = 6
        next_waypoint = cur_waypoint
    else:
        for key in available_waypoints:
            max_cur_dist = dist_to_waypoint(key)
            if max_cur_dist > dist_to_considered_waypoint:
                dist_to_considered_waypoint = max_cur_dist
                next_waypoint = key

    available_waypoints[next_waypoint] = available_waypoints[next_waypoint] - 1
    if available_waypoints[next_waypoint] == 0:
        del available_waypoints[next_waypoint]

    cur_waypoint = next_waypoint
    return dist_to_considered_waypoint 

while available_waypoints:
    dist_result += max_dist_to_next_waypoint()

print(dist_result)
# output = open("output2.txt", "a")
# output.write(str(datetime.now()) + ':\n')
# output.write('Result: ' + str(dist_result) + '\n')
# output.close()