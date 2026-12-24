from dataclasses import dataclass
from enum import Enum, auto

def partA(inp: str):
    globals = {'acc': 2026}
    code = '\n'.join(line + ' else acc' if 'if' in line else line for line in inp.split('\n'))
    exec(code, globals)
    return globals['acc']


class BodyType(Enum):
    SUM  = auto()
    DIFF = auto()

class CondType(Enum):
    LT = auto()
    GT = auto()

@dataclass
class Statement:
    body: tuple[BodyType, int]
    cond: tuple[CondType, int] | None

def merge_intervals(I: list[tuple[int, int]]) -> list[tuple[int, int]]:
    I = list(sorted(I))
    I_ = []

    l_c, r_c = I[0]
    for l, r in I[1:]:
        if l-1 <= r_c:r_c = r
        else:
            I_.append((l_c, r_c))
            l_c, r_c = l, r
    I_.append((l_c, r_c))

    return I_

def partB(inp: str):
    # Parsing
    S: list[Statement] = []
    for line in inp.split('\n'):
        line = line[6:]
        if 'if' in line:
            body, cond = line.split(' if ')

            body_lhs, body_op, body_rhs = body.split()
            if   body_op == '+': body_type, body_operand = BodyType.SUM, int(body_rhs)
            elif body_op == '-': body_type, body_operand = BodyType.DIFF, int(body_lhs)
            else: raise Exception("Something has gone wrong...")

            _, cond_op, cond_rhs = cond.split()
            if   cond_op == '<': cond_type, cond_operand = CondType.LT, int(cond_rhs)
            elif cond_op == '>': cond_type, cond_operand = CondType.GT, int(cond_rhs)
            else: raise Exception("Something has gone wrong...")

            S.append(Statement((body_type, body_operand), (cond_type, cond_operand)))
        else:
            body_lhs, body_op, body_rhs = line.split()
            if   body_op == '+': body_type, body_operand = BodyType.SUM, int(body_rhs)
            elif body_op == '-': body_type, body_operand = BodyType.DIFF, int(body_lhs)
            else: raise Exception("Something has gone wrong...")

            S.append(Statement((body_type, body_operand), None))

    # Working backwards using ranges 
    S = S[::-1]
    I = [(2026, 2026)]
    for s in S:
        # Pretty straight-forward cases solving for previous variable:
        # `acc_1 = acc_0 + c` => `acc_0 = acc_1 - c`
        # `acc_1 = c - acc_0` => `acc_0 = c - acc_1`
        if s.cond is None and s.body[0] == BodyType.SUM:
            I = {(l - s.body[1], r - s.body[1])  for l, r in I}
            I = merge_intervals(I)
            continue

        if s.cond is None and s.body[0] == BodyType.DIFF:
            I = {(s.body[1] - r, s.body[1] - l)  for l, r in I}
            I = merge_intervals(I)
            continue

        # We handle if statements by solving for the previous variable like
        # above, but we also check if it satisfies the condition.
        #
        # There's also a possibility that the current variable *does not*
        # satisfy the condition, therefore the previous variable must be of the
        # same value.
        #
        # Also we carefully handle the fact that we're working with intervals
        # although I'm too lazy to explain how. It's not that complicated lowk
        # so just read the code.
        I_ = []
        for l, r in I:
            if   s.body[0] == BodyType.SUM:  n_l = l - s.body[1]
            elif s.body[0] == BodyType.DIFF: n_l = s.body[1] - r

            if   s.body[0] == BodyType.SUM:  n_r = r - s.body[1]
            elif s.body[0] == BodyType.DIFF: n_r = s.body[1] - l

            if   s.cond[0] == CondType.LT:
                match (l < s.cond[1], r < s.cond[1]):
                    case (False, False): I_.append((l, r))
                    case (True,  False): I_.append((s.cond[1], r))
                    case (True,  True): pass
                    case (False, True):  raise Exception("Something has gone wrong...")

                match (n_l < s.cond[1], n_r < s.cond[1]):
                    case (True,  True):  I_.append((n_l, n_r))
                    case (True,  False): I_.append((n_l, s.cond[1]-1))
                    case (False, False): pass
                    case (False, True):  raise Exception("Something has gone wrong...")

            elif s.cond[0] == CondType.GT:
                match (l > s.cond[1], r > s.cond[1]):
                    case (False, False): I_.append((l, r))
                    case (False, True):  I_.append((l, s.cond[1]))
                    case (True,  True):  pass
                    case (True,  False): raise Exception(f"Something has gone wrong: {l}, {r}")

                match (n_l > s.cond[1], n_r > s.cond[1]):
                    case (True,  True):  I_.append((n_l, n_r))
                    case (False, True):  I_.append((s.cond[1]+1, n_r))
                    case (False, False): pass
                    case (True,  False): raise Exception("Something has gone wrong...")

        I = merge_intervals(I_)

    return sum(r - l + 1 for l, r in I)
        

if __name__ == '__main__':
    import sys

    infile = sys.argv[1] if len(sys.argv) > 1 else 'd11.in'
    inp = open(infile).read().strip()
    print(f'A: {partA(inp[::])}')
    print(f'B: {partB(inp[::])}')

