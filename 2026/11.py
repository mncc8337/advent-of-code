def exec(acc, ins):
    ins_type = ins[3]
    has_condition = len(ins) > 5
    condition_type = None
    condition_param = None

    if has_condition:
        condition_type = ins[7]
        condition_param = int(ins[8])

    condition_met = True
    if has_condition:
        condition_met = False
        if condition_type == '<':
            condition_met = acc < condition_param
        if condition_type == '>':
            condition_met = acc > condition_param

    if condition_met:
        if ins_type == "+":
            acc += int(ins[4])
        if ins_type == '-':
            acc = int(ins[2]) - acc

    return acc


acc = 2026
while True:
    inp = input()
    if inp == "done":
        break
    acc = exec(acc, inp.split(" "))
print("part1:", acc)
