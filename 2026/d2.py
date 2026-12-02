from collections import Counter

path = list("roygbv")

def get_route_len(given_route):
    global path
    path_len = 0
    i = 0
    for x in given_route:
        if x == path[i]:
            path_len += len(path)
        else:
            for j in range(1, len(path)):
                idx = (i + j + len(path)) % len(path)
                if x == path[idx]:
                    i = idx
                    path_len += j
    return path_len

def make_new_route_from_old(original_route):
    global path
    new_route = []
    c = Counter(original_route)
    cost = 0
    x = original_route[0]
    while any([z for z in c if c[z] != 0]):
        if c[x] != 0:
            new_route.append(x)
            cost += len(path)
            c[x] -= 1
        else:
            curr_candidate = x
            distance = -1
            for candidate in c:
                if c[candidate] == 0:
                    continue
                cand_distance = (path.index(candidate) - path.index(x) + len(path)) % len(path)
                if cand_distance >= distance:
                    distance = cand_distance
                    curr_candidate = candidate
            new_route.append(curr_candidate)
            cost += distance
            c[curr_candidate] -= 1
            x = curr_candidate
    print("Part2: ", get_route_len(new_route))


with open('input.txt') as f:
    for line in f.readlines():
        route = list(line)
        print("Part1: ", get_route_len(route))

        make_new_route_from_old(route)