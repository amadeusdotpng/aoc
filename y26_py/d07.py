from __future__ import annotations
from collections import defaultdict, deque
from typing import DefaultDict
from dataclasses import dataclass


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
            (a,) = adj_from[v]
            if a not in P: continue
            a_p = P[a]
            off = F[v]
            P[v] = a_p + off
        
        if len(adj_from[v]) == 2:
            (a, b) = adj_from[v]
            if a not in P or b not in P: continue
            a_p, b_p = P[a], P[b]
            P[v] = (a_p + b_p) / 2

    s_p = P['SHOVEL']
    return f'{int(s_p.real)},{int(s_p.imag)}'

@dataclass
class Eqn:
    coeffs: tuple[int, ...]
    terms:  tuple[int, ...]
    eq: complex

class Parser:
    def __init__(self):
        self.loc_to_idx: dict[str, int] = {}
        self.idx_to_loc: dict[int, str] = {}
        self.idx_count = 0


    def parse(self, inp: str) -> list[list[float | complex]]:
        eqns = self._str_to_eqns(inp)
        return self._eqns_to_matrix(eqns)

    def _str_to_eqns(self, inp: str) -> list[Eqn]:
        eqns: list[Eqn] = []
        for line in inp.split('\n'):
            loc, _, rest = line.split(' ', 2)
            rest = rest.split(' ')

            if rest[0] == 'at':
                x, y = map(int, rest[1].split(','))
                idx_loc = self.get_idx(loc)

                coeffs = (1,)
                terms  = (idx_loc,)
                eq     = complex(x, y)
                eqns.append(Eqn(coeffs, terms, eq))

            elif rest[0] == 'between':
                a, b = rest[1], rest[3]
                idx_loc = self.get_idx(loc)
                idx_a = self.get_idx(a)
                idx_b = self.get_idx(b)

                coeffs = (2, -1, -1)
                terms  = (idx_loc, idx_a, idx_b)
                eq     = 0+0j
                eqns.append(Eqn(coeffs, terms, eq))

            else:
                x, y = map(int, rest[0].split(','))
                a = rest[2]
                idx_loc = self.get_idx(loc)
                idx_a = self.get_idx(a)
                
                coeffs = (1, -1)
                terms  = (idx_loc, idx_a)
                eq     = complex(x, y)
                eqns.append(Eqn(coeffs, terms, eq))

        return eqns

    def _eqns_to_matrix(self, eqns: list[Eqn]):
        import math
        n_rows, n_cols = len(eqns), self.idx_count

        # We're setting it to `math.inf` for sorting purposes later
        M = [[math.inf for _ in range(n_cols+1)] for _ in range(n_rows)]

        for row_idx, eqn in enumerate(eqns):
            M[row_idx][-1] = eqn.eq
            for coeff, term in zip(eqn.coeffs, eqn.terms):
                M[row_idx][term] = float(coeff)

        # Sort by the diagonal values of the matrix
        M = list(map(lambda x: x[1], sorted(enumerate(M), key=lambda x: x[1][x[0]])))

        # Set the `math.inf`s back to 0
        for row_idx, row in enumerate(M):
            for col_idx, n in enumerate(row):
                if n == math.inf:
                    M[row_idx][col_idx] = 0.0

        return M

    def get_idx(self, loc: str) -> int:
        if loc not in self.loc_to_idx:
            self.loc_to_idx[loc] = self.idx_count
            self.idx_to_loc[self.idx_count] = loc
            self.idx_count += 1

        return self.loc_to_idx[loc]

def gauss_jordan(M: list[list[float, complex]]) -> list[list[float, complex]]:
    n_rows, n_cols = len(M), len(M[0])
    o = 0
    for i in range(n_rows):
        print(f'\rPerforming Gauss-Jordan Elimination: {i+1}/{n_rows} ', end='')
        
        # If the `i`th row's `(i+o)`th column is a 0, then search for row that
        # isn't a 0 in the `(i+o)`th column and swap the two rows.
        #
        # If there doesn't exist such a row, then look at the next column by
        # incrementing `o` and repeat
        while M[i][i+o] == 0 and i+o < n_cols:
            k = i+1
            while k < n_rows and M[k][i+o] == 0:
                k += 1

            if k < n_rows:
                M[i], M[k] = M[k], M[i]
            else:
                o += 1

        # Divide the current row, `i`, by the left-most nonzero value (`i+o`) so the
        # left-most nonzero value is 1.
        #
        # In other words: `M[i] /= M[i][i+o]`
        divide_by = M[i][i+o]
        for j in range(i, n_cols):
            M[i][j] /= divide_by

        # Make all the other rows' `i+o`th column zero by scaling the current
        # row, `i`, by the other rows' `i+o`th column and subtracting the
        # scaled current row from the other row.
        #
        # In other words: `M[k] -= M[k][i+o] * M[i]` for all `0 <= k < n_rows` and `k != i`
        for k in range(n_rows):
            if i == k:
                continue

            multiply_by = M[k][i+o]
            for j in range(i+o, n_cols):
                M[k][j] -= multiply_by * M[i][j] 

    print()
    return M

def partB(inp: str):
    parser = Parser()
    M = parser.parse(inp)

    M = gauss_jordan(M)
    idx = parser.get_idx('X')
    for row in M:
        if row[idx] == 1:
            p = row[-1]
            return f'{int(p.real)},{int(p.imag)}'

    return None


if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd07.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
