def partA(inp: str):
    grid = inp.split('\n')
    B = {(y, x) for y, line in enumerate(grid) for x, c in enumerate(line) if c == '#'}
    W, H = len(grid[0]), len(grid)

    return sum(
        (y, x+l) in B and (y+l, x) in B and (y+l, x+l) in B
        for y, x in B for l in range(1, min(W-x, H-y))
    )


def partB(inp: str):
    grid = inp.split('\n')
    B = {(y, x) for y, line in enumerate(grid) for x, c in enumerate(line) if c == '#'}

    return len({
        tuple(sorted(((y1, x1), (y2, x2), (y1 + x1 - x2, x1 - y1 + y2), (y2 + x1 - x2, x2 - y1 + y2))))
        for y1, x1 in B for y2, x2 in B
        if y1 != y2 and x1 != y2 and (y1 + x1 - x2, x1 - y1 + y2) in B and (y2 + x1 - x2, x2 - y1 + y2) in B
    })

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd03.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
