from itertools import permutations, pairwise

data = open('input.txt', 'r').read().strip()

color_map = {}
ref = 'roygbvroygbv'

for a, b in permutations('roygbv', 2):
    start = ref.find(a)
    dist = ref[start:].find(b)
    color_map[(a, b)] = dist
    color_map[(a, a)] = 6

sol = color_map[('r', data[0])]
sol += sum([color_map[a, b] for a, b in pairwise(data)])

print(f"A ::: {sol}")

# =====================================================================

data_dict = {}
for char in data:
    data_dict[char] = data_dict.get(char, 0) + 1

sol = 0
curr = 'r'

while sum(data_dict.values()) > 0:
    path, dist = max(
        {
            a:b for a, b in color_map.items()
            if (a[0] == curr and a[1] in data_dict)
        }.items(),
        key=lambda item: item[1]
    )

    sol += dist
    curr = path[1]
    data_dict[path[1]] -= 1

    if data_dict[path[1]] == 0:
        del data_dict[path[1]]

print(f"B ::: {sol}")
