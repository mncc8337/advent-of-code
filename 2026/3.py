map = [input()]

max_side = len(map[0])

for _ in range(max_side - 1):
    map.append(input())


def is_artificial(x, y, side):
    side -= 1
    return map[x][y] == map[x + side][y] == map[x + side][y + side] == map[x][y + side] == '#'


# given 2 interger points, we can always
# construct a square with 4 interger points
# x2, y2 must always larger than x1, y1
def is_artificial_rotated(x1, y1, x2, y2, max_idx):
    dx = x2 - x1
    dy = y2 - y1
    p1 = (x1, y1)
    p2 = (x2, y2)
    p3 = (x2 - dy, y2 + dx)
    p4 = (x1 - dy, y1 + dx)
    if p3[0] < 0 or p4[0] < 0 or p3[1] > max_idx or p4[1] > max_idx:
        return
    return map[p1[0]][p1[1]] == map[p2[0]][p2[1]] == map[p3[0]][p3[1]] == map[p4[0]][p4[1]] =='#'


count = 0
rotated_count = 0
for x in range(0, max_side):
    for y in range(0, max_side):
        if map[x][y] != '#':
            continue
        for side in range(2, min(max_side - x, max_side - y) + 1):
            if is_artificial(x, y, side):
                count += 1
        for x2 in range(x + 1, max_side):
            for y2 in range(y + 1, max_side):
                # one optimization is to change the range of for-loops
                # to avoid out of bound check
                if is_artificial_rotated(x, y, x2, y2, max_side - 1):
                    rotated_count += 1
print("part1:", count)
print("part2:", count + rotated_count)
