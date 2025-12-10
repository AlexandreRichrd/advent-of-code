def max_joltage_k(bank: str, k: int) -> int:
    digits = bank.strip()
    n = len(digits)

    if k > n:
        raise ValueError(f"k={k} est plus grand que la longueur de la banque ({n}).")

    to_remove = n - k
    stack = []

    for ch in digits:
        while stack and to_remove > 0 and stack[-1] < ch:
            stack.pop()
            to_remove -= 1
        stack.append(ch)
    if len(stack) > k:
        stack = stack[:k]

    return int("".join(stack))


def total_output_joltage(banks: list[str], k: int) -> int:
    total = 0
    for bank in banks:
        total += max_joltage_k(bank, k)
    return total


def main():
    with open("input-2.txt", "r", encoding="UTF-8") as f:
        input1 = f.read()

    banks = [line.strip() for line in input1.splitlines() if line.strip()]
    part1_k = 2
    part1_answer = total_output_joltage(banks, part1_k)

    part2_k = 12
    part2_answer = total_output_joltage(banks, part2_k)

    print(f"Part 1 (k={part1_k}) - Total output joltage :", part1_answer)
    print(f"Part 2 (k={part2_k}) - Total output joltage :", part2_answer)


if __name__ == "__main__":
    main()