from itertools import pairwise
from collections import Counter

def partA(inp: str):
    col, arr = 'roygbv', [6,1,2,3,4,5]
    instr_mapping = {c: dict(zip(col, arr[len(arr)-i:]+arr[:len(arr)-i])) for i, c in enumerate(col)}
    
    return sum(instr_mapping[a][b] for a, b in pairwise('r'+inp))


def partB(inp: str):
    col, arr = 'roygbv', [6,1,2,3,4,5]
    instr_mapping = {c: dict(zip(col, arr[len(arr)-i:]+arr[:len(arr)-i])) for i, c in enumerate(col)}
    counts = Counter(inp)
    return sum(
        (counts[a] - (0 if i == 0 else 1)) * instr_mapping[a][a] + (instr_mapping[a][b] if b != '_' else 0)
        for i, (a, b) in enumerate(pairwise('r'+col[1:][::-1]+'_'))
    )


if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd02.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
