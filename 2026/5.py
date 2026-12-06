def insert(display, num):
    print(f"[{num}]", end=' ')
    if display == "0":
        return num
    else:
        return display + num


def multiply(display, num):
    print(f"[*{num}]", end=' ')
    return str(int(display) * int(num))


def divide(display, num):
    print(f"[/{num}]", end=' ')
    return str(int(int(display) / int(num)))


def replace(display, a, b):
    print(f"[{a}->{b}]", end=' ')
    return display.replace(a, b)


def octal(display):
    print("[oct]", end=' ')
    return oct(int(display))[2:]


def delete(display):
    print("[bksp]", end=' ')
    display = display[:-1]
    if display == "":
        display = "0"
    return display


def find(num_set, operation_set, operations):
    if len(operations) == 3:
        display = operations[0]("0")
        display = operations[1](display)
        display = operations[2](display)
        print(display)
        num_set.add(display)
        return

    for op in operation_set:
        find(num_set, operation_set, operations + [op])


num_set = set()
operation_set = []
numbers = []

buttons = input().split(' ')
for button in buttons:
    content = button[1:-1]
    if content[0] in "0123456789":
        if len(content) == 1:
            operation_set.append(lambda display, a=content[0]: insert(display, a))
        else:
            operation_set.append(lambda display, a=content[0], b=content[3]: replace(display, a, b))
    elif content[0] == '*':
        operation_set.append(lambda display, a=content[1]: multiply(display, a))
    elif content[0] == '/':
        operation_set.append(lambda display, a=content[1]: divide(display, a))
    elif content[0] == 'o':
        operation_set.append(lambda display: octal(display))
    elif content[0] == 'b':
        operation_set.append(lambda display: delete(display))

find(num_set, operation_set, [])

sum = 0
for num in num_set:
    if len(num) == 0:
        continue
    sum += int(num)
print("part1:", sum)
