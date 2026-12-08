def partA(inp: str):
    seed, S, L = inp.split('\n')
    seed = seed.split(' ')[-1]
    S = int(S.split(' ')[-1])
    L = int(L.split(' ')[-1])
    
    i = 0
    while len(seed) < S+L-1:
        seed += seed[i:2*i+1][::-1]
        i += 1

    return seed[S-1:S+L-1]

def partB(inp: str):
    pass

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd08.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
