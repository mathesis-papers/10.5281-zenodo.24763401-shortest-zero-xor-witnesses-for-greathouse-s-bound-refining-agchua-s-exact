from argparse import ArgumentParser
from collections import Counter
from pathlib import Path


def exact_end(start):
    if start == 0:
        return 0
    successor = start + 1
    dyadic_part = successor & -successor
    if dyadic_part == successor:
        return 3 * (successor // 2)
    return successor + 2 * dyadic_part


def first_hit(start):
    if start == 0:
        return (0, 1, (1, 1))
    counts = Counter({start: 1})
    shortest = {start: (1, 1)}
    for endpoint in range(start + 1, (5 * (start + 1)) // 3 + 1):
        counts.update({value ^ endpoint: count for value, count in counts.items()})
        for value, (length, ways) in tuple(shortest.items()):
            destination = value ^ endpoint
            candidate = length + 1
            if destination not in shortest or candidate < shortest[destination][0]:
                shortest[destination] = (candidate, ways)
            elif candidate == shortest[destination][0]:
                shortest[destination] = (candidate, shortest[destination][1] + ways)
        if counts[0]:
            return endpoint, counts[0], shortest[0]
    raise ValueError(f'No zero-XOR subset in range at {start}')


def exponent(start):
    successor = start + 1
    dyadic_part = successor & -successor
    valuation = dyadic_part.bit_length() - 1
    return valuation + (1 if dyadic_part < successor else -1)


def main():
    parser = ArgumentParser()
    parser.add_argument('--table', type=Path, help='OEIS A359506 b-file (0 through 65537)')
    args = parser.parse_args()

    for start in range(513):
        endpoint, count, shortest = first_hit(start)
        power = exponent(start) if start else 0
        assert endpoint == exact_end(start), start
        assert count == 1 << ((1 << power) - power - 1), start
        assert 3 * endpoint <= 5 * (start + 1), start
        successor = start + 1
        dyadic_part = successor & -successor
        expected_shortest = (1, 1) if start == 0 else (
            (3, 1) if dyadic_part == successor else (4, dyadic_part)
        )
        assert shortest == expected_shortest, start
    print('Least endpoints, subset counts, and shortest lengths and counts agree for n = 0..512.')

    if args.table:
        expected = 0
        with args.table.open() as entries:
            for line in entries:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                start, endpoint = map(int, line.split())
                assert start == expected and endpoint == exact_end(start), start
                if start:
                    assert endpoint - start == (1 << exponent(start)) + 1, start
                expected += 1
        assert expected == 65538, expected
        print('Least-endpoint and positive-gap formulas agree with OEIS A359506 for n = 0..65537 (gap for n > 0).')


if __name__ == '__main__':
    main()
