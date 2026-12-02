import aocd


def part_1(data):
    pos = 0
    t = 0
    for n in ({"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}[l] for l in data):
        x = (n - pos) % 6
        if x == 0:
            x = 6
        t += x
        pos = n
    return t


def part_2(data):
    return len(data) * 6 - 5


def main():
    data = [x for x in aocd.get_data(day=2, year=2026).splitlines()][0]
    print(part_1(data))
    print(part_2(data))


if __name__ == "__main__":
    main()
