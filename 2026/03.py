import aocd
import utils


def part_1(data):
    total = 0
    grid = dict(utils.as_grid(data))
    max_x, max_y = sorted(grid.keys())[-1]
    for (x, y), c in grid.items():
        if c == ".":
            continue
        for i in range(1, max(max_x, max_y) + 1):
            if (
                grid.get(((x + i), y)) == "#"
                and grid.get((x + i, y + i)) == "#"
                and grid.get((x, y + i)) == "#"
            ):
                total += 1

    return total


def part_2(data):
    total = 0
    grid = dict(utils.as_grid(data))
    max_x, max_y = sorted(grid.keys())[-1]
    for (x, y), c in grid.items():
        if c == ".":
            continue
        for i in range(1, max(max_x, max_y) + 1):
            for rot in range(i):
                if (
                    grid.get(((x + i - rot), y + rot)) == "#"
                    and grid.get((x - rot, y + i - rot)) == "#"
                    and grid.get((x + i - 2 * rot, y + i)) == "#"
                ):
                    total += 1
    return total


def main():
    data = [x for x in aocd.get_data(day=3, year=2026).splitlines()]
    print(part_1(data))
    print(part_2(data))


if __name__ == "__main__":
    main()
