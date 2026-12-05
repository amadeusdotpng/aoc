from itertools import product
from collections import deque
from types import LambdaType

def parse_buttons(inp: str) -> list[LambdaType]:
    B = [(lambda disp: disp)]
    for b in inp.split(' '):
        t = b[1:-1]
        if t[1:3] == '->':
            B.append(lambda disp, t=t: disp.replace(t[0], t[3]))
        elif t[0] == '*':
            B.append(lambda disp, t=t: str(int(disp) * int(t[1])))
        elif t[0] == '/':
            B.append(lambda disp, t=t: str(int(disp) // int(t[1])))
        elif t == 'oct':
            B.append(lambda disp, t=t: f'{int(disp):o}')
        elif t == 'bksp':
            B.append(lambda disp, t=t: '0' if len(disp) == 1 else disp[:-1])
        elif t[0].isdigit():
            B.append(lambda disp, t=t: t[0] if disp == '0' else disp + t[0])

    return B


def partA(inp: str):
    B = parse_buttons(inp)
    seen = set()
    for ((idx1, b1), (idx2, b2), (idx3, b3)) in product(enumerate(B), repeat=3):
        num = b3(b2(b1('0')))
        seen.add(int(num))
    return sum(seen)


def partB(inp: str):
    B = parse_buttons(inp)

    seen = set([0])
    Q = deque(['0'])
    while Q:
        disp = Q.pop()
        for b in B:
            num = b(disp)
            if len(num) > 4: continue
            if int(num) in seen: continue

            seen.add(int(num))
            Q.append(num)

    return sum(seen)

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd05.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
