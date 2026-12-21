def partA(inp: str):
    globals = {'acc': 412}
    code = '\n'.join(line + ' else acc' if 'if' in line else line for line in inp.split('\n'))
    exec(code, globals)
    return globals['acc']


def partB(inp: str):
    pass

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd11.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')

