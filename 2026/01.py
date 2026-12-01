import aocd

import collections
import functools
import operator


def part_1(data):
    return functools.reduce(
        operator.mul, [x[0] for x in collections.Counter(map(int, data)).most_common(3)], 1
    )


def part_2(data):
    return functools.reduce(
        operator.mul,
        [x[0] for x in sorted(collections.Counter(map(int, data)).items(), key=lambda y: y[1])][:3],
        1,
    )


def main():
    data = [x for x in aocd.get_data(day=1, year=2026).splitlines()]
    print(part_1(data))
    print(part_2(data))


if __name__ == "__main__":
    main()
