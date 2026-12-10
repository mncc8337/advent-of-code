map = [list(input())]
size = len(map[0])

for _ in range(size - 1):
    map.append(list(input()))

cost_map = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


# detect possible connection
def probe(row, col, countdots=True):
    # up down left right
    dir = [False, False, False, False]
    connection_count = 0
    if col > 0:
        left = map[row][col - 1]
        dir[2] = left == "-" or left == "F" or left == "L"
        dir[2] |= left == "." and countdots
        connection_count += int(dir[2])
    if col < size - 1:
        right = map[row][col + 1]
        dir[3] = right == "-" or right == "J" or right == "7"
        dir[3] |= right == "." and countdots
        connection_count += int(dir[3])
    if row > 0:
        up = map[row - 1][col]
        dir[0] = up == "|" or up == "F" or up == "7"
        dir[0] |= up == "." and countdots
        connection_count += int(dir[0])
    if row < size - 1:
        down = map[row + 1][col]
        dir[1] = down == "|" or down == "J" or down == "L"
        dir[1] |= down == "." and countdots
        connection_count += int(dir[1])

    # auto retry
    if countdots and connection_count != 2:
        return probe(row, col, False)

    return tuple(dir)


def cost():
    c = 0
    for row in range(size):
        for col in range(size):
            if map[row][col] not in cost_map:
                continue
            c += cost_map[map[row][col]] * (row + 1 + col * 1000)
    return c


changed = True
while changed:
    changed = False
    for row in range(size):
        for col in range(size):
            if map[row][col] != '.':
                continue
            up, down, left, right = probe(row, col)
            if int(up) + int(down) + int(left) + int(right) != 2:
                continue
            if up and down:
                map[row][col] = '|'
                changed = True
            elif left and right:
                map[row][col] = '-'
                changed = True
            elif up:
                if right:
                    map[row][col] = 'L'
                    changed = True
                if left:
                    map[row][col] = 'J'
                    changed = True
            elif down:
                if right:
                    map[row][col] = 'F'
                    changed = True
                if left:
                    map[row][col] = '7'
                    changed = True

print()
for row in map:
    print(''.join(row))

print("part1:", cost())
