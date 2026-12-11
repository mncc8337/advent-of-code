from dataclasses import dataclass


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


ins_list = []
while True:
    inp = input()
    if inp == "done":
        break
    ins_list.append(parse(inp.split(" ")))

print("part1:", exec(2026, ins_list))


# def exec_reverse(acc, rev_ins_list, current_ins_id):
#     if current_ins_id == len(rev_ins_list):
#         return 1
#
#     parsed_ins = rev_ins_list[current_ins_id]
#     new_acc = None
#
#     if parsed_ins[0] == "+":
#         # y = x + a -> x = y - a
#         new_acc = acc - parsed_ins[1]
#     elif parsed_ins[0] == "-":
#         # y = a - x -> x = a - y
#         new_acc = parsed_ins[1] - acc
#
#     new_acc_condition_met = True
#     acc_condition_met = True
#     if len(parsed_ins) > 2:
#         new_acc_condition_met = False
#         acc_condition_met = False
#         if parsed_ins[2] == '<':
#             new_acc_condition_met = new_acc < parsed_ins[3]
#             acc_condition_met = acc < parsed_ins[3]
#         if parsed_ins[2] == '>':
#             new_acc_condition_met = new_acc > parsed_ins[3]
#             acc_condition_met = acc > parsed_ins[3]
#
#     new_count = 0
#     if new_acc_condition_met:
#         # this branch does not exist if new_acc (candidate prev acc)
#         # does not meet the condition
#         new_count += exec_reverse(new_acc, rev_ins_list, current_ins_id + 1)
#     if not acc_condition_met and acc != new_acc:
#         # similarily, this branch does not exist if acc (candidate prev acc)
#         # does meet the condition
#         new_count += exec_reverse(acc, rev_ins_list, current_ins_id + 1)
#
#     return new_count
#
#
# # theoretically this should work but it takes too long
# print("part2:", exec_reverse(2026, ins_list[::-1], 0))

# instead of searching for the exact values that yield 2026
# by applying instruction in reverse like the theoretical one,
# we apply the original instructions to intervals of integer
# and keep track of the counting of each interval
# a Segment from `start` to `end` ([start, end] interval) with `count` means
# every integer in that range has the counting of `count` so far


@dataclass
class Segment:
    start: int
    end: int
    count: int


def shift_segments(segments, op, val):
    if op == "+":
        for s in segments:
            s.start += val
            s.end += val
    elif op == '-':
        for s in segments:
            s_start = s.start
            s.start = val - s.end
            s.end = val - s_start
    else:
        raise Exception("no way")


def normalize(segments):
    # merge overlapping intervals or intervals with the same count

    # record the change of count on each point/event
    events = {}

    for s in segments:
        if s.count == 0:
            continue

        events[s.start] = events.get(s.start, 0) + s.count
        events[s.end + 1] = events.get(s.end + 1, 0) - s.count

    result = []
    count = 0
    prev = None

    # reconstruct the list of segments
    # this works because the original segment is in one piece
    # so every splitted segment must have exactly 2 adjacent segments
    # except those in the border
    for pos in sorted(events):
        if prev is not None and prev < pos and count != 0:
            if result and result[-1].end + 1 == prev and result[-1].count == count:
                result[-1].end = pos - 1
            else:
                result.append(Segment(prev, pos - 1, count))

        count += events[pos]
        prev = pos

    segments[:] = result


def exec_segments(segments, ins_list):
    for ins in ins_list:
        op, val = ins[0], ins[1]

        if len(ins) <= 2:
            # no condition, just shift the segments
            shift_segments(segments, op, val)
        else:
            cond, threshold = ins[2], ins[3]

            unchanged = []
            changed = []

            # split the originals segments into 2 parts: changed and unchanged
            for s in segments:
                if cond == "<":
                    if s.start < threshold:
                        changed.append(Segment(
                            s.start,
                            min(s.end, threshold - 1),
                            s.count
                        ))
                    if s.end >= threshold:
                        unchanged.append(Segment(
                            max(s.start, threshold),
                            s.end,
                            s.count
                        ))

                elif cond == ">":
                    if s.end > threshold:
                        changed.append(Segment(
                            max(s.start, threshold + 1),
                            s.end,
                            s.count
                        ))
                    if s.start <= threshold:
                        unchanged.append(Segment(
                            s.start,
                            min(s.end, threshold),
                            s.count
                        ))

                else:
                    raise Exception("no way")

            # shift the changed, then merge both parts
            shift_segments(changed, op, val)
            segments[:] = unchanged + changed
            normalize(segments)


segments = [Segment(-1e30, 1e30, 1)]
exec_segments(segments, ins_list)


count = 0
for s in segments:
    print(s)
    if s.start <= 2026 and s.end >= 2026:
        # the puzzle input seems to always lead to a single [2026, 2026] segment
        # this is just to be absolutely sure that we counted correct
        count += s.count
print("part2:", count)
