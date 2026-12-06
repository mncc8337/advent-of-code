prog = input()

offset = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

dist = 0
curr = "r"   # we always start from red
for c in prog:
    dist += offset[c] - offset[curr]
    if offset[c] <= offset[curr]:
        dist += 6
    curr = c

print(dist)
