def is_invalid_part1(n: int) -> bool:
    s = str(n)
    if len(s) % 2 != 0:
        return False

    half = len(s) // 2
    return s[:half] == s[half:]


def is_invalid_part2(n: int) -> bool:
    s = str(n)
    n_len = len(s)

    for L in range(1, n_len // 2 + 1):
        if n_len % L != 0:
            continue

        motif = s[:L]
        repetitions = n_len // L

        if repetitions >= 2 and motif * repetitions == s:
            return True

    return False


def solve(filename: str, part: int) -> int:
    with open(filename) as f:
        data = f.read().strip()

    if part == 1:
        is_invalid = is_invalid_part1
    elif part == 2:
        is_invalid = is_invalid_part2
    else:
        raise ValueError("part doit être 1 ou 2")

    total = 0
    ranges = data.split(",")

    for range_item in ranges:
        start, end = map(int, range_item.split("-"))
        for i in range(start, end + 1):
            if is_invalid(i):
                total += i

    return total


if __name__ == "__main__":
    print("Partie 1 :", solve("input-1.txt", part=1))
    print("Partie 2 :", solve("input-2.txt", part=2))