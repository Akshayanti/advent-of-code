from collections import Counter

sample = 'sample.txt'
input_file = 'input.txt'
c = Counter()
c2 = Counter()

# with open(sample) as f:
with open(input_file) as f:
    for line in f:
        id = int(line.strip())
        c[id] += 1
        c2[id] -= 1

res = 1
for x, y in c.most_common(3):
    res *= x
print("part1: ", res)

res2 = 1
for x, y in c2.most_common(3):
    res2 *= x
print("part2: ", res2)