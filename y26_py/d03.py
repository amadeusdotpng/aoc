def partA(inp: str):
    grid = inp.split('\n')
    B = {(y, x) for y, line in enumerate(grid) for x, c in enumerate(line) if c == '#'}
    W, H = len(grid[0]), len(grid)

    count = 0
    for (y, x) in B:
        L = min(W-x, H-y)
        for l in range(1,L):
            if (y,   x+l) not in B: continue
            if (y+l, x  ) not in B: continue
            if (y+l, x+l) not in B: continue
            count += 1

    return count



def partB(inp: str):
    grid = inp.split('\n')
    B = {(y, x) for y, line in enumerate(grid) for x, c in enumerate(line) if c == '#'}

    S = set()
    for b1 in B:
        y1, x1 = b1
        for b2 in B:
            y2, x2 = b2
            if y1 == y2 and x1 == x2: continue

            dy, dx = y1 - y2, x1 - x2
            b3 = (y1 + dx, x1 - dy)
            b4 = (y2 + dx, x2 - dy)
            
            if b3 not in B: continue
            if b4 not in B: continue

            S.add(tuple(sorted((b1, b2, b3, b4))))

    return len(S)

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd03.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
