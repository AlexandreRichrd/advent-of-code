f = open("input-2.txt")

input = f.read()

lines = input.split("\n")

ranges = []
ids = []

for line in lines:
    if '-' in line:
        ranges.append(line)
    elif line.strip() != "":
        ids.append(line)

print('-----RANGES----')
print(ranges)
print('-----IDS----')
print(ids)
print('---------')

parsed_ranges = []

for r in ranges:
    a, b = r.split('-')
    parsed_ranges.append((int(a), int(b)))

print (parsed_ranges)
print('----FRESH COUNT-----')

fresh_count = 0
for id_str in ids:
    id = int(id_str)
    for bot, top in parsed_ranges:
        if bot <= id <= top:
            fresh_count += 1
            break

print(fresh_count)

parsed_ranges.sort(key=lambda x: x[0])

merged = []

for bot, top in parsed_ranges:
    if not merged:
        merged.append([bot, top])
    else:
        last_bot, last_top = merged[-1]
        if bot <= last_top + 1:
            merged[-1][1] = max(last_top, top)
        else:
            merged.append([bot, top])


print('----MERGED-----')
print(merged)

total_fresh_count = 0
for bot, top in merged:
    total_fresh_count += top - bot +1


print("-----TOTAL FRESH COUNT-----")
print(total_fresh_count)