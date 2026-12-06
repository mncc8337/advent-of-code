prog = input()

offset_map = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

count = {
    "r": 0,
    "o": 0,
    "y": 0,
    "g": 0,
    "b": 0,
    "v": 0,
}


def get_offset(prev, curr):
    dist = offset_map[curr] - offset_map[prev]
    if offset_map[curr] <= offset_map[prev]:
        dist += 6
    return dist


dist = 0
prev = "r"
for curr in prog:
    count[curr] += 1
    dist += get_offset(prev, curr)
    prev = curr

print("part1:", dist)

# just copy the suggestion algo

non_zero = []
for ins in count.keys():
    if count[ins] > 0:
        non_zero.append(ins)

dist = 0
prev = "r"
while len(non_zero) > 0:
    ins = non_zero[0]
    max_offset = get_offset(prev, non_zero[0])
    for i in range(1, len(non_zero)):
        offset = get_offset(prev, non_zero[i])
        if offset > max_offset:
            max_offset = offset
            ins = non_zero[i]
    print(ins * count[ins], end='')
    dist += max_offset + 6 * (count[ins] - 1)
    prev = ins
    non_zero.remove(ins)
print("\npart2:", dist)
