from collections import defaultdict, deque
from typing import DefaultDict

def partA(inp: str):
    P: dict[str, complex] = {}
    F: dict[str, complex] = {}
    B: set[str] = set()

    adj_from: dict[str, set[str]] = {}
    adj_to: dict[str, set[str]] = {}
    in_degree: DefaultDict[str, int] = defaultdict(int)

    for line in inp.split('\n'):
        loc, _, rest = line.split(' ', 2)
        rest = rest.split(' ')
        if rest[0] == 'at':
            P[loc] = complex(*map(int, rest[1].split(',')))

        elif rest[0] == 'between':
            a, b = rest[1], rest[3]
            B.add(loc)
            adj_from[loc] = { a, b }
            in_degree[loc] = 2

            if a not in adj_to: adj_to[a] = set()
            if b not in adj_to: adj_to[b] = set()
            adj_to[a] |= { loc }
            adj_to[b] |= { loc }

        else:
            a = rest[2]
            F[loc] = complex(*map(int, rest[0].split(',')))
            adj_from[loc] = { a }
            in_degree[loc] = 1

            if a not in adj_to: adj_to[a] = set()
            adj_to[a] |= { loc }


    V: list[str] = []
    Q = deque([v for v in P])
    while Q:
        v = Q.popleft()
        V.append(v)
        if v not in adj_to:
            continue
        for e in adj_to[v]:
            in_degree[e] -= 1
            if in_degree[e] == 0:
                Q.append(e)


    for v in V:
        if v in P: continue

    
        if len(adj_from[v]) == 1:
            print(v, adj_from[v])
            (a,) = adj_from[v]
            if a not in P: continue
            a_p = P[a]
            off = F[v]
            P[v] = a_p + off
        
        if len(adj_from[v]) == 2:
            (a, b) = adj_from[v]
            if a not in P or b not in P: continue
            a_p, b_p = P[a], P[b]
            c_p = a_p + b_p
            P[v] = complex(c_p.real // 2, c_p.imag // 2)

    s_p = P['SHOVEL']
    return f'{int(s_p.real)},{int(s_p.imag)}'


def partB(inp: str):
    P: dict[str, complex] = {}
    F: dict[str, complex] = {}
    B: set[str] = set()

    adj_from: dict[str, set[str]] = {}
    adj_to: dict[str, set[str]] = {}
    in_degree: DefaultDict[str, int] = defaultdict(int)

    for line in inp.split('\n'):
        loc, _, rest = line.split(' ', 2)
        rest = rest.split(' ')
        if rest[0] == 'at':
            P[loc] = complex(*map(int, rest[1].split(',')))

        elif rest[0] == 'between':
            a, b = rest[1], rest[3]
            B.add(loc)
            adj_from[loc] = { a, b }
            in_degree[loc] = 2

            if a not in adj_to: adj_to[a] = set()
            if b not in adj_to: adj_to[b] = set()
            adj_to[a] |= { loc }
            adj_to[b] |= { loc }

        else:
            a = rest[2]
            F[loc] = complex(*map(int, rest[0].split(',')))
            adj_from[loc] = { a }
            in_degree[loc] = 1

            if a not in adj_to: adj_to[a] = set()
            adj_to[a] |= { loc }


    V: list[str] = []
    Q = deque([v for v in P])
    while Q:
        v = Q.popleft()
        V.append(v)
        if v not in adj_to:
            continue
        for e in adj_to[v]:
            in_degree[e] -= 1
            if in_degree[e] == 0:
                Q.append(e)


    for v in V:
        if v in P: continue
        if len(adj_from[v]) == 1:
            print(v, adj_from[v])
            (a,) = adj_from[v]
            if a not in P: continue
            a_p = P[a]
            off = F[v]
            P[v] = a_p + off
        if len(adj_from[v]) == 2:
            (a, b) = adj_from[v]
            if a not in P or b not in P: continue
            a_p, b_p = P[a], P[b]
            c_p = a_p + b_p
            P[v] = complex(c_p.real // 2, c_p.imag // 2)

    s_p = P['WFFG']
    return f'{int(s_p.real)},{int(s_p.imag)}'

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd07.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
