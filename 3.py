map = [input()]

max_side = len(map[0])

for _ in range(max_side - 1):
    map.append(input())


def is_artificial(x, y, side):
    side -= 1
    return map[x][y] == map[x + side][y] == map[x + side][y + side] == map[x][y + side] == '#'


count = 0
for x in range(0, max_side):
    for y in range(0, max_side):
        if map[x][y] != '#':
            continue
        for side in range(2, min(max_side - x, max_side - y) + 1):
            if is_artificial(x, y, side):
                count += 1
print(count)
