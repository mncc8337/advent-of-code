map = {}

first = -1
second = -1
third = -1


def add_max(new_max):
    global first, second, third

    if first == -1 or map[new_max] > map[first]:
        third = second
        second = first
        first = new_max
    elif second == -1 or map[new_max] > map[second]:
        third = second
        second = new_max
    elif third == -1 or map[new_max] > map[third]:
        third = new_max


while True:
    num = int(input())
    if num == -1:
        break

    if map.get(num, -1) == -1:
        map[num] = 0
    map[num] += 1
    add_max(num)

print(first, map[first], second, map[second], third, map[third])
print(first * second * third)
