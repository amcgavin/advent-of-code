import aocd
import operator
import functools
from match import RegexMatch
import collections


def append(r, l):
    return int(f"{l}{r}")


def floordiv(d, n):
    return n // d


def backspace(l):
    return int(f"{l}"[:-1] or 0)


def octal(l):
    return int(f"{oct(l)}"[2:])


def replace(i, j, l):
    return int(f"{l}".replace(i, j))


def calc(start, buttons, remaining=3, seen=None, path=None):
    if path is None:
        path = []
    if seen is None:
        seen = collections.defaultdict(list)

    seen[start].append(path)
    if remaining == 0:
        return seen

    for s, button in buttons:
        seen.update(calc(button(start), buttons, remaining - 1, seen, path + [s]))
    return seen


def part_1(data):
    buttons = []
    for s in data.replace("[", "").replace("]", "").split(" "):
        match RegexMatch(s):
            case RegexMatch(r"\*(\d)", [i]):
                buttons.append((s, functools.partial(operator.mul, int(i))))
            case RegexMatch(r"^(\d)$", [i]):
                buttons.append((s, functools.partial(append, i)))
            case RegexMatch(r"/(\d)", [i]):
                buttons.append((s, functools.partial(floordiv, int(i))))
            case RegexMatch(r"(\d)->(\d)", [i, j]):
                buttons.append((s, functools.partial(replace, i, j)))
            case RegexMatch("bksp"):
                buttons.append((s, backspace))
            case RegexMatch("oct"):
                buttons.append((s, octal))

    seen = calc(0, buttons)
    return sum(seen.keys())


def part_2(data):
    buttons = []
    for s in data.replace("[", "").replace("]", "").split(" "):
        match RegexMatch(s):
            case RegexMatch(r"\*(\d)", [i]):
                buttons.append((s, functools.partial(operator.mul, int(i))))
            case RegexMatch(r"^(\d)$", [i]):
                buttons.append((s, functools.partial(append, i)))
            case RegexMatch(r"/(\d)", [i]):
                buttons.append((s, functools.partial(floordiv, int(i))))
            case RegexMatch(r"(\d)->(\d)", [i, j]):
                buttons.append((s, functools.partial(replace, i, j)))
            case RegexMatch("bksp"):
                buttons.append((s, backspace))
            case RegexMatch("oct"):
                buttons.append((s, octal))

    seen = {0}
    q = []
    for _, b in buttons:
        q.append((0, b))

    while q:
        s, button = q.pop(0)
        n = button(s)
        if n in seen:
            continue
        if n > 9999:
            continue
        q.extend((n, b) for _, b in buttons)
        seen.add(n)

    return sum(seen)


def main():
    data = [x for x in aocd.get_data(day=5, year=2026).splitlines()][0]
    print(part_1(data))
    print(part_2(data))


if __name__ == "__main__":
    main()
