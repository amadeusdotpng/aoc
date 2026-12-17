from itertools import cycle
def is_valid(barcode: str, instr: str):
    if len(instr) > len(barcode): return False

    instr_iter = cycle(instr)
    return all(c2 == '?' or c1 == c2 for c1, c2 in zip(instr_iter, barcode))


def partA(inp: str):
    barcodes = inp.split('\n')
    C = 'roygbv'
    total = 0
    for k, barcode in enumerate(barcodes):
        # print(f'{k}/{len(barcodes)}')
        if all(c == '?' for c in barcode):
            total += 1
            continue

        # print(barcode)
        L = len(barcode) + 1
        
        S = set(C if barcode[0] == '?' else barcode[0])
        for i in range(2, L):
            print(f'{i}/{L}')
            early_break = False
            S0 = {s for s in S if is_valid(barcode[:i], s)}
            S1 = {s+c for s in S for c in C if is_valid(barcode[:i], s+c)}
            S = S0 | S1
            for s in S:
                if is_valid(barcode, s):
                    S = {s}
                    early_break = True

            if early_break:
                break

        total += len(min(S, key=lambda x: len(x)))
    return total
        

def partB(inp: str):
    barcode = ''.join(line for line in inp.split('\n'))
    C = 'roygbv'
    total = 0
    L = len(barcode) + 1
    
    S = set(C if barcode[0] == '?' else barcode[0])
    for i in range(2, L):
        print(f'{i}/{L}')
        print(barcode[:i])
        print(f'S:  {S}')

        S0 = {s for s in S if is_valid(barcode[:i], s)}
        S1 = {s+c for s in S for c in C if is_valid(barcode[:i], s+c)}
        S = S0 | S1
        print(f'S0: {S0}')
        print(f'S1: {S1}')
        print(f'S:  {S}')
        print()
    # print()

    total += len(min(S, key=lambda x: len(x)))
    return total

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd04.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    # print(f'B: {partB(inp[::])}')
