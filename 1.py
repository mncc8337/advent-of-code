map = {}
most_group = []
least_group = []

while True:
    num = int(input())
    if num == -1:
        break

    if map.get(num, -1) == -1:
        map[num] = 0
    map[num] += 1


for num in map.keys():
    if len(most_group) < 3:
        most_group.append(num)
    else:
        # replace the smallest of them all
        min_idx = 0
        if map[most_group[min_idx]] > map[most_group[1]]:
            min_idx = 1
        if map[most_group[min_idx]] > map[most_group[2]]:
            min_idx = 2
        if map[most_group[min_idx]] < map[num]:
            most_group[min_idx] = num

    if len(least_group) < 3:
        least_group.append(num)
    else:
        # replace the largest of them all
        max_idx = 0
        if map[least_group[max_idx]] < map[least_group[1]]:
            max_idx = 1
        if map[least_group[max_idx]] < map[least_group[2]]:
            max_idx = 2
        if map[least_group[max_idx]] > map[num]:
            least_group[max_idx] = num

print("part1:")
print(
    most_group[0],
    map[most_group[0]],
    most_group[1],
    map[most_group[1]],
    most_group[2],
    map[most_group[2]],
)
print(most_group[0] * most_group[1] * most_group[2])
print("part2:")
print(
    least_group[0],
    map[least_group[0]],
    least_group[1],
    map[least_group[1]],
    least_group[2],
    map[least_group[2]],
)
print(least_group[0] * least_group[1] * least_group[2])
