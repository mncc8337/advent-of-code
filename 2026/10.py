def probe(map, row, col):
    lst = []
    if map[row - 1][col] == ".":
        lst.append((row - 1, col))
    if map[row + 1][col] == ".":
        lst.append((row + 1, col))
    if map[row][col - 1] == ".":
        lst.append((row, col - 1))
    if map[row][col + 1] == ".":
        lst.append((row, col + 1))

    if map[row - 1][col] == "S":
        lst.append((row - 1, col))
    if map[row + 1][col] == "S":
        lst.append((row + 1, col))
    if map[row][col - 1] == "S":
        lst.append((row, col - 1))
    if map[row][col + 1] == "S":
        lst.append((row, col + 1))
    return lst


def bfs(map, row, col):
    visited = set()
    queue = []
    dist = {}

    queue.append((row, col))
    visited.add((row, col))
    dist[(row, col)] = 0

    while len(queue) > 0:
        cell = queue[0]
        queue.pop(0)
        if map[cell[0]][cell[1]] == "S":
            return dist[cell]

        for ncell in probe(map, *cell):
            if ncell in visited:
                continue
            queue.append(ncell)
            visited.add(cell)
            dist[ncell] = dist[cell] + 1
    return -1


def calc(map):
    res = 0
    for r in range(len(map)):
        for c in range(len(map[0])):
            if map[r][c] != "@":
                continue
            d = bfs(map, r, c)
            if d == -1:
                raise Exception("how")
            res += d
    return res


maps = [[]]

while True:
    inp = input()
    if inp == "done":
        break
    if inp == "":
        maps.append([])
        continue
    maps[-1].append(list(inp))

part1 = 1
for map in maps:
    part1 *= calc(map)
print("part1:", part1)
