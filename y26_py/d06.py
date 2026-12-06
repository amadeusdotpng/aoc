from __future__ import annotations
from collections import defaultdict, deque
from typing import DefaultDict
from itertools import permutations
import matplotlib.pyplot as plt

LOG = False

class Vertex:
    def __init__(self, id: str):
        self.id = id
        self.adj_directed:   set[str] = set()
        self.adj_undirected: set[str] = set()
        self.t: Vertex | None = None
        self.r: Vertex | None = None
        self.b: Vertex | None = None
        self.l: Vertex | None = None
        self.in_degree: int = 0

    def __eq__(self, other: Vertex):
        return self.id == other.id

    def __str__(self):
        return self.id

def log(*msg):
    if LOG:
        print(', '.join(str(m) for m in msg))


def partA(inp: str):
    V: dict[str, Vertex] = defaultdict(Vertex)
    P: dict[str, complex] = {}
    P_: dict[complex, str] = {}


    nv = Vertex('_')
    V['_'] = nv

    for line in inp.split('\n'):
        v, rest = line.split('-')
        adj = set(rest.split(','))

        if v not in V:
            V[v] = Vertex(v)
        V[v].adj_directed   |= adj
        V[v].adj_undirected |= adj

        for e in adj:
            if e not in V:
                V[e] = Vertex(e)
            V[e].adj_undirected.add(v)
            V[e].in_degree += 1

    assert all(len(V[v].adj_undirected) <= 4 for v in V)

    root = [v for v in V if v != nv.id][0]
    P[root] = 0 + 0j
    S = set()
    Q = deque([root])
    while Q:
        v = Q.popleft()
        log(f'STARTING: {v}')
        S.add(v)
        v = V[v]

        success = False
        # loop through all configurations
        for t, r, b, l in permutations(list(v.adj_undirected) + ['_' for _ in range(4 - len(v.adj_undirected))]):
            t, r, b, l = V[t], V[r], V[b], V[l]
            t_p, r_p, b_p, l_p = P[v.id] + 1j, P[v.id] + 1, P[v.id] - 1j, P[v.id] - 1
            log(t, r, b, l)

            # `v` might have edges set already, so we make sure that the
            # configuration matches that
            if v.t is not None and v.t != t: log('1'); continue
            if v.r is not None and v.r != r: log('2'); continue
            if v.b is not None and v.b != b: log('3'); continue
            if v.l is not None and v.l != l: log('4'); continue

            # there might already be something at the spot we want, so we make
            # sure that doesn't happen
            if t != nv and t_p in P_ and P_[t_p] != t.id: log('5'); continue
            if r != nv and r_p in P_ and P_[r_p] != r.id: log('6'); continue
            if b != nv and b_p in P_ and P_[b_p] != b.id: log('7'); continue
            if l != nv and l_p in P_ and P_[l_p] != l.id: log('8'); continue


            # these are parallel vertices, so they should have no shared
            # vertices. if they do, they aren't parallel
            tb = list((t.adj_undirected & b.adj_undirected) - {v.id})
            rl = list((r.adj_undirected & l.adj_undirected) - {v.id})
            assert all(len(c) <= 1 for c in [tb, rl])
            if t != nv and b != nv and len(tb) != 0: log('9'); continue
            if r != nv and l != nv and len(rl) != 0: log('A'); continue


            # these are corner vertices and hopefully they'll have shared
            # corners; if not well good luck
            tr = list((t.adj_undirected & r.adj_undirected) - {v.id})
            rb = list((r.adj_undirected & b.adj_undirected) - {v.id})
            bl = list((b.adj_undirected & l.adj_undirected) - {v.id})
            lt = list((l.adj_undirected & t.adj_undirected) - {v.id})
            assert all(len(c) <= 1 for c in [tr, rb, bl, lt])
            
            tr = V[tr[0]] if tr else None
            rb = V[rb[0]] if rb else None
            bl = V[bl[0]] if bl else None
            lt = V[lt[0]] if lt else None
            tr_p, rb_p, bl_p, lt_p = P[v.id] + 1 + 1j, P[v.id] + 1 - 1j, P[v.id] - 1 - 1j, P[v.id] - 1 + 1j
            if tr: t.r = tr; r.t = tr; P[tr.id] = tr_p; P_[tr_p] = tr.id
            if rb: r.b = rb; b.r = rb; P[rb.id] = rb_p; P_[rb_p] = rb.id
            if bl: b.l = bl; l.b = bl; P[bl.id] = bl_p; P_[bl_p] = bl.id
            if lt: l.t = lt; t.l = lt; P[lt.id] = lt_p; P_[lt_p] = lt.id


            # it's an OK configuration, so we set stuff. however, we don't want
            # the null vertex to be set
            if t != nv: v.t = t; t.b = v; P[t.id] = t_p; P_[t_p] = t.id
            if r != nv: v.r = r; r.l = v; P[r.id] = r_p; P_[r_p] = r.id
            if b != nv: v.b = b; b.t = v; P[b.id] = b_p; P_[b_p] = b.id
            if l != nv: v.l = l; l.r = v; P[l.id] = l_p; P_[l_p] = l.id

            success = True
            break

        if success:
            log(f'SUCCESS: {v} - {v.t}, {v.r}, {v.b}, {v.l}; {P.values()}')
            log()
        if not success:
            log(f'FAILED: {v} - {v.adj_undirected}, {P[v.id]}, {P.values()}')
            log()
            break

        # add edges to Q
        for e in v.adj_undirected:
            if e in S:
                continue
            Q.append(e)
            S.add(e)
    if LOG:
        X, Y, T = [list(i) for i in zip(*[(P[v.id].real, P[v.id].imag, v.id) for v in V.values() if v.id in P is not None])]
        fig, ax = plt.subplots()
        ax.scatter(X, Y)
        for i, label in enumerate(T):
            ax.annotate(label, (X[i], Y[i]), xytext=(5,5), textcoords='offset points')
        plt.show()

    min_x = min((p for p in P.values()), key=lambda p: p.real).real
    max_x = max((p for p in P.values()), key=lambda p: p.real).real
    min_y = min((p for p in P.values()), key=lambda p: p.imag).imag
    max_y = max((p for p in P.values()), key=lambda p: p.imag).imag
    mid_x = (min_x + max_x) // 2
    mid_y = (min_y + max_y) // 2

    # P = [(v.p, v.id) for v in V.values()]
    # print(P)
    return P_[complex(mid_x, mid_y)]

        



def partB(inp: str):
    V: dict[str, Vertex] = defaultdict(Vertex)
    P: dict[str, complex] = {}
    P_: dict[complex, str] = {}


    nv = Vertex('_')
    V['_'] = nv

    for line in inp.split('\n'):
        v, rest = line.split('-')
        adj = set(rest.split(','))

        if v not in V:
            V[v] = Vertex(v)
        V[v].adj_directed   |= adj
        V[v].adj_undirected |= adj

        for e in adj:
            if e not in V:
                V[e] = Vertex(e)
            V[e].adj_undirected.add(v)
            V[e].in_degree += 1

    assert all(len(V[v].adj_undirected) <= 4 for v in V)

    root = '1'
    P[root] = 0 + 0j
    S = set([root, '2', '3'])
    Q = deque([root])
    while Q:
        v = Q.popleft()
        log(f'STARTING: {v}')
        S.add(v)
        v = V[v]

        success = False
        # loop through all configurations
        for t, r, b, l in permutations(list(v.adj_undirected) + ['_' for _ in range(4 - len(v.adj_undirected))]):
            t, r, b, l = V[t], V[r], V[b], V[l]
            t_p, r_p, b_p, l_p = P[v.id] + 1j, P[v.id] + 1, P[v.id] - 1j, P[v.id] - 1
            log(t, r, b, l)

            # `v` might have edges set already, so we make sure that the
            # configuration matches that
            if v.t is not None and v.t != t: log('1'); continue
            if v.r is not None and v.r != r: log('2'); continue
            if v.b is not None and v.b != b: log('3'); continue
            if v.l is not None and v.l != l: log('4'); continue

            # there might already be something at the spot we want, so we make
            # sure that doesn't happen
            if t != nv and t_p in P_ and P_[t_p] != t.id: log('5'); continue
            if r != nv and r_p in P_ and P_[r_p] != r.id: log('6'); continue
            if b != nv and b_p in P_ and P_[b_p] != b.id: log('7'); continue
            if l != nv and l_p in P_ and P_[l_p] != l.id: log('8'); continue

            if t != nv and t.id in P and P[t.id] != t_p: log("5'"); continue
            if r != nv and r.id in P and P[r.id] != r_p: log("6'"); continue
            if b != nv and b.id in P and P[b.id] != b_p: log("7'"); continue
            if l != nv and l.id in P and P[l.id] != l_p: log("8'"); continue

            # these are parallel vertices, so they should have no shared
            # vertices. if they do, they aren't parallel
            tb = list((t.adj_undirected & b.adj_undirected) - {v.id})
            rl = list((r.adj_undirected & l.adj_undirected) - {v.id})
            assert all(len(c) <= 1 for c in [tb, rl])
            if t != nv and b != nv and len(tb) != 0: log('9'); continue
            if r != nv and l != nv and len(rl) != 0: log('A'); continue


            # these are corner vertices and hopefully they'll have shared
            # corners; if not well good luck
            tr = list((t.adj_undirected & r.adj_undirected) - {v.id})
            rb = list((r.adj_undirected & b.adj_undirected) - {v.id})
            bl = list((b.adj_undirected & l.adj_undirected) - {v.id})
            lt = list((l.adj_undirected & t.adj_undirected) - {v.id})
            assert all(len(c) <= 1 for c in [tr, rb, bl, lt])

            
            tr = V[tr[0]] if tr else None
            rb = V[rb[0]] if rb else None
            bl = V[bl[0]] if bl else None
            lt = V[lt[0]] if lt else None

            tr_p, rb_p, bl_p, lt_p = P[v.id] + 1 + 1j, P[v.id] + 1 - 1j, P[v.id] - 1 - 1j, P[v.id] - 1 + 1j
            if tr: t.r = tr; r.t = tr; P[tr.id] = tr_p; P_[tr_p] = tr.id
            if rb: r.b = rb; b.r = rb; P[rb.id] = rb_p; P_[rb_p] = rb.id
            if bl: b.l = bl; l.b = bl; P[bl.id] = bl_p; P_[bl_p] = bl.id
            if lt: l.t = lt; t.l = lt; P[lt.id] = lt_p; P_[lt_p] = lt.id


            # it's an OK configuration, so we set stuff. however, we don't want
            # the null vertex to be set
            if t != nv: v.t = t; t.b = v; P[t.id] = t_p; P_[t_p] = t.id
            if r != nv: v.r = r; r.l = v; P[r.id] = r_p; P_[r_p] = r.id
            if b != nv: v.b = b; b.t = v; P[b.id] = b_p; P_[b_p] = b.id
            if l != nv: v.l = l; l.r = v; P[l.id] = l_p; P_[l_p] = l.id

            success = True
            break

        if success:
            log(f'SUCCESS: {v} - {v.t}, {v.r}, {v.b}, {v.l}; {P.values()}')
            log()
        if not success:
            log(f'FAILED: {v} - {v.adj_undirected}, {P[v.id]}, {P.values()}')
            log()
            break

        # add edges to Q
        for e in v.adj_undirected:
            if e in S:
                continue
            Q.append(e)
            S.add(e)

    # stuff for part 2
    p2026 = (int(P['2026'].real), int(P['2026'].imag))
    p3 = (int(P['3'].real), int(P['3'].imag))
    if P['2'].imag < P[root].imag:
        p2026 = (p2026[0], -p2026[1])
        p3 = (p3[0], -p3[1])

    if P['2'].real > P[root].real:
        p2026 = (-p2026[0], p2026[1])
        p3 = (-p3[0], p3[1])

    if p3[0] < P[root].real and p3[1] < P[root].imag:
        p2026 = (-p2026[1], -p2026[0])

    X, Y, T, C = [list(i) for i in zip(*[(P[v.id].real, P[v.id].imag, v.id, '#FF0000' if v.id in ['1', '2', '3', '2026', '972'] else '#0000FF') for v in V.values() if v.id in P is not None])]
    fig, ax = plt.subplots()
    ax.scatter(X, Y, c=C, zorder=2)
    for v in V.values():
        for e in v.adj_undirected:
            vx, vy = P[v.id].real, P[v.id].imag
            ex, ey = P[V[e].id].real, P[V[e].id].imag
            ax.plot([vx, ex], [vy, ey], color='#0000FF', zorder=1)

    for i, label in enumerate(T):
        ax.annotate(label, (X[i], Y[i]), fontsize=8, xytext=(1,1), textcoords='offset points')
    plt.show()

    return f'{p2026[0] + 47},{p2026[1] + 30}'

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd06.in'
    inp = open(infile).read().strip()
    # print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
