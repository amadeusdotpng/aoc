from dataclasses import dataclass, field
from collections import deque
import heapq

def base_bfs(
    M: set[complex],
    S: complex,
    p: complex
) -> dict[complex, int]:
    E = {z: None for z in [0-1j, 1+0j, 0+1j, -1+0j]}
    Q = deque([(0, p)])
    seen = set([p])
    while Q:
        l, v = Q.popleft()
        if v != p and v.imag == 0:        E[ 0-1j] = l+1
        if v != p and v.real == 0:        E[-1+0j] = l+1
        if v != p and v.imag == S.imag-1: E[ 0+1j] = l+1
        if v != p and v.real == S.real-1: E[ 1+0j] = l+1
        for dv in [-1j, 1, 1j, -1]:
            v_ = v + dv

            if not (0 <= v_.real <= S.real-1) or not (0 <= v_.imag <= S.imag-1):
                continue

            if v_ in M:
                continue

            if v_ in seen:
                continue

            Q.append((l+1, v_))
            seen.add(v_)

    return E

def solve_base(
    M: set[complex],
    S: complex
) -> dict[tuple[complex, complex], int]:
    E: dict[tuple[complex, complex], int] = {}
    w_mid, h_mid = S.real // 2, S.imag // 2

    for z in [0-1j, 1+0j, 0+1j, -1+0j]:
        p = (
            complex(w_mid,    0       ) if z == 0-1j else
            complex(S.real-1, h_mid   ) if z == 1+0j else
            complex(w_mid,    S.imag-1) if z == 0+1j else
            complex(0,        h_mid   )
        )
        e_p = base_bfs(M, S, p)
        E |= {(z, k): e_p[k] for k in e_p}

    return E

@dataclass(order=True)
class Node:
    l: int
    df_v: complex = field(compare=False)
    v:    complex = field(compare=False)

def rec_bfs(
    M: list[str],
    S: complex,
    E: dict[str, dict[tuple[complex, complex], int]],
    df_p: complex,
    p: complex
) -> dict[complex, int]:
    E_ = {z: None for z in [0-1j, 1+0j, 0+1j, -1+0j]}
    Q = [Node(0, df_p, p)]
    while Q:
        N = heapq.heappop(Q)
        l, df_v, v = N.l, N.df_v, N.v
        m = M[int(v.imag)][int(v.real)]

        if v != p and E[m][(df_v,  0-1j)] is not None and v.imag == 0:
            assert v.real == S.real // 2
            E_[ 0-1j] = l+E[m][(df_v,  0-1j)]

        if v != p and E[m][(df_v, -1+0j)] is not None and v.real == 0:
            assert v.imag == S.imag // 2
            E_[-1+0j] = l+E[m][(df_v, -1+0j)]

        if v != p and E[m][(df_v,  0+1j)] is not None and v.imag == S.imag-1:
            assert v.real == S.real // 2
            E_[ 0+1j] = l+E[m][(df_v,  0+1j)]

        if v != p and E[m][(df_v,  1+0j)] is not None and v.real == S.real-1:
            assert v.imag == S.imag // 2
            E_[ 1+0j] = l+E[m][(df_v,  1+0j)]

        for dt_v in [0-1j, 1+0j, 0+1j, -1+0j]:
            v_ = v + dt_v

            if not (0 <= v_.real <= S.real-1) or not (0 <= v_.imag <= S.imag-1):
                continue

            if E[m][(df_v, dt_v)] is None:
                continue
            
            l_ = l + E[m][(df_v, dt_v)]
            heapq.heappush(Q, Node(l_, -dt_v, v_))

    return E_

def solve_rec(
    M: list[str],
    S: complex,
    E: dict[str, dict[tuple[complex, complex], int]],
) -> dict[tuple[complex, complex], int]:
    E_: dict[tuple[complex, complex], int] = {}
    w_mid, h_mid = S.real // 2, S.imag // 2

    for z in [0-1j, 1+0j, 0+1j, -1+0j]:
        p = (
            complex(w_mid,    0       ) if z == 0-1j else
            complex(S.real-1, h_mid   ) if z == 1+0j else
            complex(w_mid,    S.imag-1) if z == 0+1j else
            complex(0,        h_mid   )
        )
        e_p = rec_bfs(M, S, E, z, p)
        E_ |= {(z, k): e_p[k] for k in e_p}
    
    return E_

def partA(inp: str):
    M: dict[str, tuple[list[str], set[complex]]] = {}
    for room_info in inp.split('\n\n\n'):
        name, rec_map, base_map = room_info.split('\n\n')

        name = name[6]
        rec_map = rec_map.split('\n')
        base_map = {complex(x, y) for y, line in enumerate(base_map.split('\n')) for x, c in enumerate(line) if c == '#'}

        M[name] = (rec_map, base_map)

    rec, _ = M['T']
    S = complex(len(rec[0]), len(rec))
    E = {k: solve_base(M[k][1], S) for k in M}
    for _ in range(9):
        E = {k: solve_rec(M[k][0], S, E) for k in M}

    return E['T'][(-1, 1)]-1
    
def partB(_: str):
    return r'''yay i solved all 12 days! github: amadeusdotpng
  |\      _,,,---,,_
  /,`.-'`'    -.  ;-;;,_
 |,4-  ) )-,_..;\ (  `'-'
'---''(_/--'  `-'\_)  Felix Lee <flee@cse.psu.edu>
'''

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd12.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
