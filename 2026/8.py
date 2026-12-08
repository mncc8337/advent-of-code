seed = input().split(' ')[-1]
pstart = int(input().split(' ')[-1])
pend = int(input().split(' ')[-1])

# step 1 add 1 char to the prev str
# step 2 add 2 char to the prev str
# step n add n char to the prev str
# by step n, we have added n(n-1)/2 chars to the original string
# to get the password, the string must be at least pstart + pend in length
# solve pstart + pend = len(seed) + n(n-1)/2 for n then round up,
# then we got the number of steps to perform

step = 1
while len(seed) < pstart + pend:
    substr = seed[step - 1: 2 * step - 1]
    seed += substr[::-1]
    step += 1

print("part1:", seed[pstart - 1: pstart + pend - 1])
