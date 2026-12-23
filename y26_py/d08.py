from functools import cache

def f(x: int, l: int):
    return x if x < l else int(((1 + 8*(x-l))**(1/2) - 1) / 2)

def g(x: int, l: int):
    return sum(k for k in range(x+1))+l

def idx(x: int, l: int):
    return 0 if x < l else x-g(f(x, l), l)

@cache
def query(s: str, i: int) -> str:
    if i < len(s):
        return s[i]
    
    offset = idx(i, len(s))
    j = 2*f(i, len(s)) - offset
    return query(s, j)


def partA(inp: str):
    seed, S, L = inp.split('\n')
    seed = seed.split(' ')[-1]
    S = int(S.split(' ')[-1])
    L = int(L.split(' ')[-1])

    return ''.join(query(seed, S-1+l)[::-1][:L] for l in range(L))

def partB(inp: str):
    seed, S, L = inp.split('\n')
    seed = seed.split(' ')[-1]
    S = int(S.split(' ')[-1]) + 100_000_000_000_000
    L = int(L.split(' ')[-1])

    return ''.join(query(seed, S-1+l)[::-1][:L] for l in range(L))

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd08.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
