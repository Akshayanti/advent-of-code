seed = ""
pass_index = -1
pass_len = -1
def read_input(file_name, part2=False):
    global seed, pass_index, pass_len
    with open(file_name, "r") as file:
        for line in file.readlines():
            if "Seed" in line:
                _, seed = line.strip().split("Seed: ")
            if "start" in line:
                _, pass_index = line.strip().split("Password start: ")
                if part2:
                    pass_index = int(pass_index) + 100_000_000_000_000
                else:
                    pass_index = int(pass_index)
            if "length" in line:
                _, pass_len = line.strip().split("Password length: ")
                pass_len = int(pass_len)
    generate_password()

def generate_password():
    global pass_index, pass_len, seed
    pass_str = "".join([x for x in seed])
    index = 0
    while len(pass_str) < pass_len+pass_index:
        pass_str += pass_str[index:2*index+1][::-1]
        index += 1
    print(pass_str[pass_index-1:pass_index+pass_len-1])
    print(pass_str)

read_input('sample.txt')
read_input('input.txt')