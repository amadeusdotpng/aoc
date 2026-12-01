from collections import Counter

def partA(inp: str):
    count = Counter(map(int, inp.split('\n')))
    (a, _), (b, _), (c, _) = count.most_common(3)
    return a * b * c


def partB(inp: str):
    count = Counter(map(int, inp.split('\n')))
    (a, _), (b, _), (c, _) = count.most_common()[-3:]
    return a * b * c

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd01.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
