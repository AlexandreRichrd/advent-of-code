import re
from collections import deque

def parse_line(line):
    m = re.search(r'\[([.#]+)\]', line)
    pattern = m.group(1)
    nb_lights = len(pattern)
    # print(f'Patern: {pattern} et light: {nb_lights}')

    target = 0
    for i, char in enumerate(pattern):
        if char == '#':
            target |= (1 << i)
    
    # print(f'target: {target}')

    before_bracket = line.split('{')[0]

    buttons = []

    for content in re.findall(r'\(([^)]*)\)', before_bracket):
        content = content.strip()
        if not content:
            continue
        indices = [int(x) for x in content.split(',') if x.strip() != '']
        button = 0
        for i in indices:
            button |= 1 << i
        buttons.append(button)

    return nb_lights, target, buttons    

def min_press(nb_lights: int, target: int, buttons):
    start = 0

    max = 1 << nb_lights
    visited = [-1] * max
    visited[start] = 0

    queue = deque([start])

    while queue:
        state = queue.popleft()
        dist = visited[state]

        for button in buttons:
            new_state = state ^ button
            if visited[new_state] == -1:
                visited[new_state] = dist + 1
                if new_state == target:
                    return visited[new_state]
                queue.append(new_state)


def parse_line_part_2(line):
    m = re.search(r'\{([^}]*)\}', line)
    target_str = m.group(1)
    target = [int(x) for x in target_str.split(',') if x.strip() != '']
    nb_cpt = len(target)

    before_bracket = line.split('{')[0]

    buttons = []

    for content in re.findall(r'\(([^)]*)\)', before_bracket):
        content = content.strip()
        if not content:
            continue
        indices = [int(x) for x in content.split(',') if x.strip() != '']
        buttons.append(indices)

    return target, nb_cpt, buttons

def min_press_joltage_test(target, nb_cpt, buttons):

    nb_buttons = len(buttons)
    target = list(target)

    order = sorted(range(nb_buttons), key=lambda j: -len(buttons[j]))

    best = [float("inf")]

    max_cover = 0
    for idx in range(nb_buttons):
        max_cover = max(max_cover, len(buttons[idx]))
    if max_cover == 0:
        return float("inf")
    def dfs(pos, counters, presses_so_far):
        if presses_so_far >= best[0]:
            return

        total_deficit = 0
        for i in range(nb_cpt):
            d = target[i] - counters[i]
            if d < 0:
                return
            total_deficit += d

        if total_deficit == 0:
            best[0] = presses_so_far
            return

        min_extra = (total_deficit + max_cover - 1) // max_cover
        if presses_so_far + min_extra >= best[0]:
            return

        if pos == nb_buttons:
            return

        b_idx = order[pos]
        indices = buttons[b_idx]

        if not indices:
            dfs(pos + 1, counters, presses_so_far)
            return

        max_presses_here = min(target[i] - counters[i] for i in indices)
        for k in range(max_presses_here, -1, -1):
            if presses_so_far + k >= best[0]:
                continue

            if k == 0:
                dfs(pos + 1, counters, presses_so_far)
            else:
                new_counters = counters[:]
                for i in indices:
                    new_counters[i] += k
                dfs(pos + 1, new_counters, presses_so_far + k)
    start_counters = [0] * nb_cpt
    dfs(0, start_counters, 0)

    if best[0] == float("inf"):
        raise RuntimeError("Pas de solution trouvée pour cette machine")

    return best[0]

def min_press_joltage(target, nb_cpt, buttons):
    inc_vect = []
    for button in buttons:
        v = [0] * nb_cpt
        for i in button:
            v[i] += 1
        inc_vect.append(tuple(v))
    
    start = tuple(0 for i in range(nb_cpt))
    target_t = tuple(target)
    if target_t == start: 
        return 0
    
    queue = deque([start])
    visited = {start: 0}

    while queue:
        state = queue.popleft()
        dist = visited[state]

        for inc in inc_vect:
            new = []
            ok = True
            for current_val, inc_val, target_val in zip(state, inc, target_t):
                n_current_val = current_val + inc_val
                if n_current_val > target_val:
                    ok = False
                    break
                new.append(n_current_val)
            if not ok:
                continue
            new_state = tuple(new)
            if new_state in visited:
                continue

            visited[new_state] = dist + 1
            if new_state == target_t:
                return dist + 1
            queue.append(new_state)

with open("input-2.txt", "r", encoding="UTF-8") as f:
    input1 = f.read()

lines = input1.strip().splitlines()
total = 0

for line in lines:
    if not line.strip():
        continue
    parsed = parse_line(line)
    if parsed is None:
        continue
    nb_lights, target, buttons = parsed

    presses = min_press(nb_lights, target, buttons)
    total += presses


print(f'pres total lights: {total}')

total_part_two = 0
for line in lines:
    if not line.strip():
        continue
    parsed = parse_line_part_2(line)
    if parsed is None:
        continue
    target, cb_cpt, buttons = parsed

    presses = min_press_joltage_test(target, cb_cpt, buttons)
    total_part_two += presses

print(f"Part 2: {total_part_two}")