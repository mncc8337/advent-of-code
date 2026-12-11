def parse(ins):
    parsed_ins = []

    if ins[3] == "+":
        parsed_ins.append("+")
        parsed_ins.append(int(ins[4]))
    if ins[3] == '-':
        parsed_ins.append("-")
        parsed_ins.append(int(ins[2]))

    if len(ins) > 5:
        parsed_ins.append(ins[7])
        parsed_ins.append(int(ins[8]))

    # parsed_ins has this structure:
    # [0]: ins type
    # [1]: ins param
    # [2]: condition type
    # [3]: condition param
    return tuple(parsed_ins)


def exec(acc, ins_list):
    for ins in ins_list:
        condition_met = True
        if len(ins) > 2:
            condition_met = False
            if ins[2] == '<':
                condition_met = acc < ins[3]
            if ins[2] == '>':
                condition_met = acc > ins[3]

        new_acc = None
        if ins[0] == "+":
            new_acc = acc + ins[1]
        if ins[0] == '-':
            new_acc = ins[1] - acc
        if condition_met:
            acc = new_acc

    return acc


def exec_reverse(acc, rev_ins_list, current_ins_id):
    if current_ins_id == len(rev_ins_list):
        return 1

    parsed_ins = rev_ins_list[current_ins_id]
    new_acc = None

    if parsed_ins[0] == "+":
        # y = x + a -> x = y - a
        new_acc = acc - parsed_ins[1]
    elif parsed_ins[0] == "-":
        # y = a - x -> x = a - y
        new_acc = parsed_ins[1] - acc

    new_acc_condition_met = True
    acc_condition_met = True
    if len(parsed_ins) > 2:
        new_acc_condition_met = False
        acc_condition_met = False
        if parsed_ins[2] == '<':
            new_acc_condition_met = new_acc < parsed_ins[3]
            acc_condition_met = acc < parsed_ins[3]
        if parsed_ins[2] == '>':
            new_acc_condition_met = new_acc > parsed_ins[3]
            acc_condition_met = acc > parsed_ins[3]

    new_count = 0
    if new_acc_condition_met:
        # this branch does not exist if new_acc (candidate prev acc)
        # does not meet the condition
        new_count += exec_reverse(new_acc, rev_ins_list, current_ins_id + 1)
    if not acc_condition_met and acc != new_acc:
        # similarily, this branch does not exist if acc (candidate prev acc)
        # does meet the condition
        new_count += exec_reverse(acc, rev_ins_list, current_ins_id + 1)

    return new_count


ins_list = []
while True:
    inp = input()
    if inp == "done":
        break
    ins_list.append(parse(inp.split(" ")))

print("part1:", exec(2026, ins_list))

# theoretically this should work but it takes too long
print("part2:", exec_reverse(2026, ins_list[::-1], 0))
