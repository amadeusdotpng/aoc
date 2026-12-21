from itertools import batched, zip_longest
def is_valid(B: str, L: int):
    return all(
        all(
            C[i] in {'?', None} or C[j] in {'?', None} or C[i] == C[j]
            for i in range(len(C))
            for j in range(len(C))
        ) for C in zip_longest(*batched(B, L))
    )
    
def partA(inp: str):
    T = 0
    for B in inp.split('\n'):
        for L in range(1, len(B)+1):
            if is_valid(B, L):
                T += L
                break
    return T
        

def partB(inp: str):
    B = ''.join(inp.split('\n'))
    for L in range(1, len(B)+1):
        if is_valid(B, L): return L
    return None
if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd04.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
