
def solve(puzzle):
    zero = puzzle[0].replace("x","*")
    one_ = puzzle[1].replace("x","*")
    answ = puzzle[2]
    print(puzzle)
    for i in range(0, 2**len(zero)):
        bits = (('0'*len(zero)) + '{0:b}'.format(i))[-len(zero):]
        equ = ""
        for j in range(0, len(bits)):
            bit = bits[j]
            if bit == '0': equ += zero[j]
            else: equ += one_[j]
        try:
            res = int(eval(equ))
            if i == res: print("{0}={1}".format(equ, res))
        except:
            pass

puzzles = [
    ("7+9x413", "66-51/6", 58),
    ("5-4+7", "1-945", 8),
    ("3+12/8", "5+7+52", 41),
    ("9+9/1/9", "279x4+7", 124),
]

for puzzle in puzzles:
    solve(puzzle)
