import aocd


def compare_groups(groups):
    for i in range(len(groups[0])):
        x = {groups[0][i]}.union({group[i] if len(group) > i else "?" for group in groups[1:]})
        if "?" in x:
            x.remove("?")
        if len(x) > 1:
            return False
    return True


def part_1(data):
    total = 0
    for line in data:
        for p in range(1, len(line) + 1):
            groups = [line[group * p : (group + 1) * p] for group in range(len(line) // p + 1)]
            if compare_groups(groups):
                total += p
                break

    return total


def part_2(data):
    pass


def main():
    data = [x for x in aocd.get_data(day=4, year=2026).splitlines()]
    print(part_1(data))
    print(part_1(["".join(data)]))


if __name__ == "__main__":
    main()
