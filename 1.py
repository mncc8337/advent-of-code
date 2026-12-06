map = {}
most_group = []


def add_max(new_max):
    global most_group

    # an ID already in the most group, when increasing count,
    # does not disqualify it from the group
    if new_max in most_group:
        return

    if len(most_group) < 3:
        most_group.append(new_max)
        return

    # replace the least of them all
    min_idx = 0
    if map[most_group[min_idx]] > map[most_group[1]]:
        min_idx = 1
    if map[most_group[min_idx]] > map[most_group[2]]:
        min_idx = 2

    if map[most_group[min_idx]] < map[new_max]:
        most_group[min_idx] = new_max


while True:
    num = int(input())
    if num == -1:
        break

    if map.get(num, -1) == -1:
        map[num] = 0
    map[num] += 1

    add_max(num)

print(
    most_group[0],
    map[most_group[0]],
    most_group[1],
    map[most_group[1]],
    most_group[2],
    map[most_group[2]],
)
print(most_group[0] * most_group[1] * most_group[2])
