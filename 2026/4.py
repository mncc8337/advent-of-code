# idea:
# part1:
# get a substring from the original code at 0:substr_len (substr_len starts at 1)
# and check if this template (substring) respects the code
# if not increase substr_len and try again
# ? is essentially the wildcard character, so on the check function
# if the template use the wildcard, apply the wildcard and continue checking
# part2:
# just join them and apply the same algo

def is_good(code, new_temp):
    substr_start = 0
    while substr_start < len(code):
        check_len = len(new_temp)
        if substr_start + check_len > len(code):
            check_len = len(code) % len(new_temp)

        for i in range(check_len):
            if code[substr_start + i] == '?':
                continue
            if new_temp[i] == '?':
                # continue, but apply the character from the code
                # to this wildcard
                new_temp[i] = code[substr_start + i]
                continue
            if code[substr_start + i] == new_temp[i]:
                continue
            return False

        substr_start += len(new_temp)
    return True


def solve(template):
    substr_len = 1
    while not is_good(template, list(template[0:substr_len])):
        substr_len += 1
    return substr_len


count = 0
part2_str = ""
while True:
    code = input()
    if code == "done":
        break
    count += solve(code)
    part2_str += code
print("part1:", count)
print("part2:", solve(part2_str))
