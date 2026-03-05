def is_valid(levels):
    if len(levels) < 2:
        return True

    direction = 0  # 0 unknown, 1 increasing, -1 decreasing

    for i in range(1, len(levels)):
        diff = levels[i] - levels[i - 1]

        if diff == 0 or abs(diff) > 3:
            return False

        if direction == 0:
            direction = 1 if diff > 0 else -1
        elif (diff > 0 and direction == -1) or (diff < 0 and direction == 1):
            return False

    return True


def is_valid_with_one_removal(levels):
    n = len(levels)
    if n <= 2:
        return True

    # If already valid, no need to remove
    if is_valid(levels):
        return True

    # Try removing one element at violation point only
    for i in range(n):
        # Instead of copying list, simulate removal inline
        prev = None
        direction = 0
        valid = True

        for j in range(n):
            if j == i:
                continue

            if prev is None:
                prev = levels[j]
                continue

            diff = levels[j] - prev

            if diff == 0 or abs(diff) > 3:
                valid = False
                break

            if direction == 0:
                direction = 1 if diff > 0 else -1
            elif (diff > 0 and direction == -1) or (diff < 0 and direction == 1):
                valid = False
                break

            prev = levels[j]

        if valid:
            return True

    return False


def count_safe_reports(filename):
    safe = 0
    with open(filename) as f:
        for line in f:
            levels = list(map(int, line.split()))
            if is_valid_with_one_removal(levels):
                safe += 1
    return safe


print(count_safe_reports("input.txt"))