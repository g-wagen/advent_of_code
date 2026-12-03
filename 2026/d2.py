with open("d2i.txt", "r") as f:
    program = f.readline()[:-1]

pattern = ["r", "o", "y", "g", "b", "v"]

instruction_ids = []

for instruction in program:
    for i, item in enumerate(pattern):
        if instruction == item:
            instruction_ids.append(i)

position = 0
last_id = 0

for i in instruction_ids:
    if i > last_id:
        position += i - last_id
        last_id = i
    elif i == last_id:
        position += len(pattern)
        last_id = i
    elif i < last_id:
        position += len(pattern) - last_id + i
        last_id = i

print(position)

make_bigger = len(pattern) + 1

for i, item in enumerate(instruction_ids):
    if item == 0:
        instruction_ids[i] = make_bigger

rearrange_ids = sorted(instruction_ids, reverse=True)

for i, item in enumerate(rearrange_ids):
    if item == make_bigger:
        rearrange_ids[i] = 0

position = 0
last_id = 0

for i in rearrange_ids:
    if i > last_id:
        position += i - last_id
        last_id = i
    elif i == last_id:
        position += len(pattern)
        last_id = i
    elif i < last_id:
        position += len(pattern) - last_id + i
        last_id = i

print(position)
