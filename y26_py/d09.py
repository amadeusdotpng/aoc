from enum import Flag, auto
from collections import defaultdict
from typing import DefaultDict

class TraceType(Flag):
    NULL = 0
    VERT = auto() # |
    HORZ = auto() # -
    TOPL = auto() # F
    TOPR = auto() # 7
    BOTL = auto() # L
    BOTR = auto() # J

    def from_chr(c: str):
        match c.upper():
            case '#': return TraceType.NULL
            case '|': return TraceType.VERT
            case '-': return TraceType.HORZ
            case 'F': return TraceType.TOPL
            case '7': return TraceType.TOPR
            case 'L': return TraceType.BOTL
            case 'J': return TraceType.BOTR
            case _: raise ValueError(f"Character must be '|', '-', '7', 'F', 'J', or 'L'.")

    def to_str(self):
        match self:
            case TraceType.NULL: return '#'
            case TraceType.VERT: return '|'
            case TraceType.HORZ: return '-'
            case TraceType.TOPL: return 'F'
            case TraceType.TOPR: return '7'
            case TraceType.BOTL: return 'L'
            case TraceType.BOTR: return 'J'
            case _: return '.'

    def print_time(self) -> int:
        match self:
            case TraceType.NULL: return 0
            case TraceType.VERT: return 2
            case TraceType.HORZ: return 3
            case TraceType.TOPL: return 5
            case TraceType.TOPR: return 7
            case TraceType.BOTL: return 11
            case TraceType.BOTR: return 13
            case _: return 0

    def all():
        return (
            TraceType.VERT |
            TraceType.HORZ |
            TraceType.TOPL |
            TraceType.TOPR |
            TraceType.BOTL |
            TraceType.BOTR 
        )

    def get_mask(self, d: complex):
        match self:
            case TraceType.NULL: return {
                 0-1j: TraceType.HORZ | TraceType.BOTL | TraceType.BOTR, # HORZ U
                 1+0j: TraceType.VERT | TraceType.TOPL | TraceType.BOTL, # VERT R
                 0+1j: TraceType.HORZ | TraceType.TOPL | TraceType.TOPR, # HORZ D
                -1+0j: TraceType.VERT | TraceType.TOPR | TraceType.BOTR, # VERT L
            }[d]
            case TraceType.VERT: return {
                 0-1j: TraceType.VERT | TraceType.TOPL | TraceType.TOPR, # VERT U
                 1+0j: TraceType.VERT | TraceType.TOPL | TraceType.BOTL, # VERT R
                 0+1j: TraceType.VERT | TraceType.BOTL | TraceType.BOTR, # VERT D
                -1+0j: TraceType.VERT | TraceType.TOPR | TraceType.BOTR, # VERT L
            }[d]
            case TraceType.HORZ: return {
                 0-1j: TraceType.HORZ | TraceType.BOTL | TraceType.BOTR, # HORZ U
                 1+0j: TraceType.HORZ | TraceType.TOPR | TraceType.BOTR, # HORZ R
                 0+1j: TraceType.HORZ | TraceType.TOPL | TraceType.TOPR, # HORZ D
                -1+0j: TraceType.HORZ | TraceType.TOPL | TraceType.BOTL, # HORZ L
            }[d]
            case TraceType.TOPL: return {
                 0-1j: TraceType.HORZ | TraceType.BOTL | TraceType.BOTR, # HORZ U
                 1+0j: TraceType.HORZ | TraceType.TOPR | TraceType.BOTR, # HORZ R
                 0+1j: TraceType.VERT | TraceType.BOTL | TraceType.BOTR, # VERT D
                -1+0j: TraceType.VERT | TraceType.TOPR | TraceType.BOTR, # VERT L
            }[d]
            case TraceType.TOPR: return {
                 0-1j: TraceType.HORZ | TraceType.BOTL | TraceType.BOTR, # HORZ U
                 1+0j: TraceType.VERT | TraceType.TOPL | TraceType.BOTL, # VERT R
                 0+1j: TraceType.VERT | TraceType.BOTL | TraceType.BOTR, # VERT D
                -1+0j: TraceType.HORZ | TraceType.TOPL | TraceType.BOTL, # HORZ L
            }[d]
            case TraceType.BOTL: return {
                 0-1j: TraceType.VERT | TraceType.TOPL | TraceType.TOPR, # VERT U
                 1+0j: TraceType.HORZ | TraceType.TOPR | TraceType.BOTR, # HORZ R
                 0+1j: TraceType.HORZ | TraceType.TOPL | TraceType.TOPR, # HORZ D
                -1+0j: TraceType.VERT | TraceType.TOPR | TraceType.BOTR, # VERT L
            }[d]
            case TraceType.BOTR: return {
                 0-1j: TraceType.VERT | TraceType.TOPL | TraceType.TOPR, # VERT U
                 1+0j: TraceType.VERT | TraceType.TOPL | TraceType.BOTL, # VERT R
                 0+1j: TraceType.HORZ | TraceType.TOPL | TraceType.TOPR, # HORZ D
                -1+0j: TraceType.HORZ | TraceType.TOPL | TraceType.BOTL, # HORZ L
            }[d]

class Board:
    def __init__(self, input: str):
        B = input.split('\n')
        assert all(len(B[0]) == len(B[i]) for i in range(1,len(B)))

        self.width = len(B[0])
        self.height = len(B)
        self.board: DefaultDict[complex, TraceType] = defaultdict(lambda: TraceType.all())
        for y, L in enumerate(B):
            for x, c in enumerate(L):
                if c == '.':
                    continue

                self.board[complex(x, y)] = TraceType.from_chr(c)

    def is_inbounds(self, p: complex) -> bool:
        return 0 <= p.real < self.width and 0 <= p.imag < self.height

    def __str__(self) -> str:
        return '\n'.join(
            ''.join(
                self.board[complex(x, y)].to_str() if complex(x, y) in self.board else
                TraceType.all().to_str()
                for x in range(self.width)
            ) for y in range(self.height)
        )

class DisjointSets:
    def __init__(self):
        self.E: DefaultDict[complex, complex | complex] = defaultdict(lambda: None)

    def normalize(self, v: complex) -> complex:
        e = self.E[v]
        while e is not None:
            v = e
            e = self.E[v]
        return v

    def add(self, v: complex):
        self.E[v];

    def join(self, a: complex, b: complex) -> bool:
        a_norm = self.normalize(a)
        b_norm = self.normalize(b)
        if a_norm == b_norm:
            return
        self.E[b_norm] = a_norm

    def in_same_set(self, a: complex, b: complex) -> bool:
        return self.normalize(a) == self.normalize(b)


def deduce_board(B: Board):
    # Horizontal Edges
    for x in range(B.width):
        p_u = complex(x, 0)
        p_d = complex(x, B.height-1)
        B.board[p_u] &= TraceType.NULL.get_mask( 1j)
        B.board[p_d] &= TraceType.NULL.get_mask(-1j)

    # Vertical Edges
    for y in range(B.height):
        p_l = complex(0, y)
        p_r = complex(B.width-1, y)
        B.board[p_l] &= TraceType.NULL.get_mask( 1)
        B.board[p_r] &= TraceType.NULL.get_mask(-1)

    # Main Algorithm
    seen = set()
    while True:
        changed = False
        items = set(B.board.items()) - seen
        for p, t in items:
            seen.add((p, t))

            if TraceType.NULL != t and t.value.bit_count() != 1:
                continue

            p_u, p_r, p_d, p_l = p-1j ,p+1 ,p+1j ,p-1

            if B.is_inbounds(p_u):
                old = B.board[p_u]
                B.board[p_u] &= t.get_mask(p_u-p)
                changed |= old != B.board[p_u]

            if B.is_inbounds(p_r):
                old = B.board[p_r]
                B.board[p_r] &= t.get_mask(p_r-p)
                changed |= old != B.board[p_r]
                
            if B.is_inbounds(p_d):
                old = B.board[p_d]
                B.board[p_d] &= t.get_mask(p_d-p)
                changed |= old != B.board[p_d]

            if B.is_inbounds(p_l):
                old = B.board[p_l]
                B.board[p_l] &= t.get_mask(p_l-p)
                changed |= old != B.board[p_l]


        if not changed:
            break

def reconstruct_loop(B: Board):
    loop_repaired = False

    # Set up make an undirected graph of the board and keep track of the components of the graph.
    E: DefaultDict[complex, set[complex]] = defaultdict(set)
    S = DisjointSets()
    NULLS = set()
    for x in range(B.width):
        for y in range(B.height):
            p = complex(x, y)
            t = B.board[p]
            if TraceType.NULL == t: NULLS.add(p); continue;
            elif TraceType.VERT == t: a, b = p-1j, p+1j
            elif TraceType.HORZ == t: a, b = p-1 , p+1 
            elif TraceType.TOPL == t: a, b = p+1j, p+1
            elif TraceType.TOPR == t: a, b = p+1j, p-1
            elif TraceType.BOTL == t: a, b = p-1j, p+1
            elif TraceType.BOTR == t: a, b = p-1j, p-1
            else: E[p]; S.add(p); continue

            if B.is_inbounds(a): E[p].add(a); E[a].add(p); S.join(p, a)
            if B.is_inbounds(b): E[p].add(b); E[b].add(p); S.join(p, b)

    # An edge e = {v, u} where v and u are vertices is called "valid" iff v and u both
    # have a degree less than two and are not in the same component.
    # 
    # For any two vertices v and u, we create an edge between v and u iff the edge e = {v, u} is "valid"
    # and e is the **only** valid edge for either v or u.
    while True:
        P = [p for p in E if len(E[p]) == 1]
        seen = set()
        if len(P) == 0:
            loop_repaired = True
            break

        changed = False
        for p in P:
            if p in seen:
                continue

            condition = lambda p, d: p+d in E and len(E[p+d]) != 2 and not S.in_same_set(p, p+d)
            e = [(p+d) for d in [-1j, 1, 1j, -1] if condition(p, d)]

            if len(e) != 1:
                continue
            
            e = e[0]
            E[p].add(e); E[e].add(p); S.join(p, e)
            seen.add(p); seen.add(e);
            changed = True

        if not changed:
            if len(P) == 2 and abs(P[0] - P[1]) == 1:
                E[P[0]].add(P[1]); E[P[1]].add(P[0])
                loop_repaired = True
            break

    # Write back the trace types to the board based on the edges in the graph
    for p in E:
        if B.board[p].value.bit_count() <= 1:
            continue

        if len(E[p]) != 2:
            continue

        a, b = E[p]
        d_a, d_b = a-p, b-p
        match (d_a, d_b):
            case (-1j, 1j) | (1j, -1j): B.board[p] = TraceType.VERT
            case (-1 , 1 ) | (1 , -1 ): B.board[p] = TraceType.HORZ
            case ( 1j,  1) | ( 1,  1j): B.board[p] = TraceType.TOPL 
            case ( 1j, -1) | (-1,  1j): B.board[p] = TraceType.TOPR 
            case (-1j,  1) | ( 1, -1j): B.board[p] = TraceType.BOTL 
            case (-1j, -1) | (-1, -1j): B.board[p] = TraceType.BOTR
            case _: raise Exception("something has gone wrong...")

    return loop_repaired


def partA(inp: str):
    B = Board(inp)
    deduce_board(B)
    T = sum(t.print_time() * (1 + int(p.imag) + 1000*int(p.real)) for p, t in B.board.items())
    return T

def partB(inp: str):
    B = Board(inp)
    while True:
        deduce_board(B)
        res = reconstruct_loop(B)
        if res:
            break

    T = sum(t.print_time() * (1 + int(p.imag) + 1000*int(p.real)) for p, t in B.board.items())
    return T

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd09.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')
