data = {}

def process_lines(list_of_lines):
    global data, seen_items
    approach_again = []
    for given_line in list_of_lines:
        item, coord_marker = given_line.strip().split(' is ')
        if "at" in coord_marker:
            _, cords = coord_marker.split('at ')
            x, y = map(int, cords.split(','))
            data[item] = {"coords": (x, y), "ready": True}
        elif "from" in coord_marker:
            cord_diff, anchor = coord_marker.split('from ')
            if anchor in data:
                x1, y1 = data[anchor]["coords"]
                x2, y2 = map(int, cord_diff.split(','))
                data[item] = {"coords": (x1 + x2, y1 + y2), "ready": True}
            elif anchor not in data and item in data:
                x1, y1 = data[item]["coords"]
                x2, y2 = map(int, cord_diff.split(','))
                data[anchor] = {"coords": (x1 - x2, y1 - y2), "ready": True}
            else:
                approach_again.append(given_line)
                seen_items.add(item)
        elif "between" in coord_marker:
            coord_marker = coord_marker.strip("between ")
            i1, i2 = coord_marker.split(' and ')
            if i1 in data and i2 in data and item not in data:
                x1, y1 = data[i1]["coords"]
                x2, y2 = data[i2]["coords"]
                data[item] = {"coords": ((x1 + x2) / 2, (y1 + y2) / 2), "ready": True}
            elif (i1 in data or i2 in data) and item in data:
                if i1 in data and i2 not in data:
                    x1, y1 = data[i1]["coords"]
                    anchor_x, anchor_y = data[item]["coords"]
                    data[i2] = {"coords": (2*anchor_x - x1, 2*anchor_y - y1), "ready": True}
                elif i1 not in data and i2 in data:
                    x1, y1 = data[i2]["coords"]
                    anchor_x, anchor_y = data[item]["coords"]
                    data[i1] = {"coords": (2*anchor_x - x1, 2*anchor_y - y1), "ready": True}
            else:
                approach_again.append(given_line)
    return approach_again

def read_input(filename):
    global data
    with open(filename) as f:
        to_process = f.readlines()
        while to_process:
            new_to_process = process_lines(to_process)
            if new_to_process == to_process:
                print(len(new_to_process))
                for x in new_to_process:
                    print(x)
                break
            to_process = new_to_process

seen_items = set()
read_input('input.txt')
print(data['SHOVEL']['coords'])
for x in sorted(data.keys()):
    print(x, data[x]['coords'])
print(len(data))
# print(data['X']['coords'])
# 10473,16877