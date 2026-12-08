from itertools import product

buttons = []
def read_buttons(filename):
    global buttons
    with open(filename) as f:
        for line in f.readlines():
            buttons = line.strip().split()


def behavior(given_buttons: list, out_state=0):
    global z
    out = out_state
    out_cand = given_buttons

    for given_button in out_cand:
        button = given_button.strip("[]")
        if button == "bksp" or '/' in button:
            a = int(button.strip("/")) if '/' in button else 10
            out = out // a
        elif "*" in button:
            out = out * int(button.strip("*"))
        elif "->" in button:
            item1, item2 = button.split("->")
            out = str(out)
            out = out.replace(item1, item2)
            out = int(out) if out != "" else 0
        elif button == "oct":
            out = oct(out)
            out = str(out)[2:]
            out = int(out) if out != "" else 0
        else:
            out = (out*pow(10, len(button))) + int(button)
    z[tuple(given_buttons)] = out
    return out


read_buttons('input.txt')
# read_buttons('sample.txt')
values = set()
z = dict()
for k in range(4):
    for x in product(buttons, repeat=k):
        values.add(behavior(list(x)))
print("Part1: ", sum(values))

z = dict()
seen = {0}
visited = {0}
while visited:
    next = set()
    for v in visited:
        for x in buttons:
            out = behavior([x], out_state=v)
            if out <= 9999 and out not in seen:
                seen.add(out)
                next.add(out)
    visited = next

print("Part2: ", sum(seen))