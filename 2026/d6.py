import math


def read_data(filename):
    global data, corner_nodes, edge_nodes, cand_nodes
    with open(filename) as f:
        for line in f.readlines():
            node, connections = line.strip().split("-")
            node = int(node)
            connections = list(map(int, connections.split(",")))
            if node not in data:
                data[node] = []
            data[node] += connections
            for x in connections:
                if x not in data:
                    data[x] = []
                data[x] += [node]
    for x in data:
        if len(data[x]) == 4:
            cand_nodes.add(x)
        elif len(data[x]) == 3:
            edge_nodes.add(x)
        elif len(data[x]) == 2:
            corner_nodes.add(x)
    print(data, len(data), sep="\n")

def find_distances(starting_nodes: list):
    global data
    seen = set(starting_nodes)
    visited = set(starting_nodes)
    dist = 0
    dist_from_start = {s: 0 for s in starting_nodes}
    while visited:
        next = set()
        dist += 1
        for node in visited:
            for item in data[node]:
                if item not in seen:
                    next.add(item)
                    seen.add(item)
                    dist_from_start[item] = dist
        visited = next
    return dist_from_start






data = {}
corner_nodes = set()
cand_nodes = set()
edge_nodes = set()
# read_data('sample.txt')
read_data('input.txt')
distances_p1 = find_distances(corner_nodes)
mid_key = -1
win_dist = -1
for x in distances_p1:
    if distances_p1[x] > win_dist:
        mid_key = x
        win_dist = distances_p1[x]
print("Part 1: ", mid_key)
n = math.sqrt(len(distances_p1))


