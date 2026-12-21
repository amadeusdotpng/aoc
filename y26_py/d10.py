from collections import deque
from dataclasses import dataclass, field
import heapq

def parse_mazes(inp: str):
    M = []
    for m in inp.split('\n\n'):
        p_tup = ()
        s_tup = ()
        m_set = set()

        for y, l in enumerate(m.split('\n')):
            for x, c in enumerate(l):
                if c == '@': p_tup = (*p_tup, complex(x, y))
                elif c == 'S': s_tup = (*s_tup, complex(x, y))
                elif c == '#': m_set.add(complex(x, y))

        M.append((p_tup, s_tup, m_set))
    return M


def individual(p: complex, s: complex, m: set[complex]):
    Q = deque([(0, p)])
    seen = set([p])
    while Q:
        l, v = Q.popleft()
        if v == s:
            return l

        for d in [-1j, 1, 1j, -1]:
            e = v+d

            if e in m: continue
            if e in seen: continue

            Q.append((l+1, e))
            seen.add(e)

@dataclass(order=True)
class Node:
    cost: int
    instr_len: int
    pos: tuple[complex] = field(compare=False)

def cache_distances(s: complex, m: set[complex]) -> dict[complex, int]:
    c = {s: 0}
    Q = deque([(0, s)])
    seen = set([s])

    while Q:
        dt, v = Q.popleft()
        for d in [-1j, 1, 1j, -1]:
            e = v+d

            if e in m: continue
            if e in seen: continue
            
            c[e] = dt + 1
            Q.append((dt+1, e))
            seen.add(e)

    return c

def broadcast(P: tuple[complex], S: tuple[complex], m: set[complex]):
    C = tuple(cache_distances(s, m) for s in S)
    h = lambda V: sum(c[v] for v, c in zip(V, C))

    Q = [Node(0, 0, P)]
    seen = set([P])
    while Q:
        N = heapq.heappop(Q)
        _, l, V = N.cost, N.instr_len, N.pos

        if all(v == s for v, s in zip(V, S)):
            return l

        for d in [-1j, 1, 1j, -1]:
            E = tuple(v if v+d in m else v+d for v in V)

            if E in seen: continue

            heapq.heappush(Q, Node(h(E)+len(V)*(l+1), l+1, E))
            seen.add(E)

def partA(inp: str):
    M = parse_mazes(inp)
    T = 1
    for P, S, m in M:
        T *= sum(individual(p, s, m) for p, s in zip(P, S))
    return T

def partB(inp: str):
    M = parse_mazes(inp)
    T = 1
    for (P, S, m) in M:
        T *= broadcast(P, S, m)
    return T

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd10.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
