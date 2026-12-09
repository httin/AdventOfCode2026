from pathlib import Path
from itertools import combinations

inp =  Path(__file__).with_name("day3.in").read_text().splitlines()
S = len(inp)
points = [(r,c) for r, line in enumerate(inp) for c, ch in enumerate(line) if ch == '#']
point_set = set(points)

# Complexity: O(N^2) with N is the number of #, which could be as large as square root of grid size
part1 = 0
for p1, p2 in combinations(points, 2):
    r1, c1 = p1
    r2, c2 = p2
    if r1 == r2 or c1 == c2: # same coordinate axes
        continue
    if abs(r1 - r2) == abs(c1 - c2) and (r1, c2) in point_set and (r2, c1) in point_set:
        part1 += 1
# Double counting: every square has two diagonals, and each diagonal
# is found once, so each square is counted twice.
print(part1 // 2)

# For each point, the only candidates are the points at offset k.
# In other words, for each (r, c) we test (r+k, c), (r, c+k) and (r+k, c+k).
# If they are all in the point set, we have found a square.
# Complexity: O(N * grid size) with N is the number of #
part1 = 0
for r, c in points:
    for k in range(1, min(S - r, S - c)):
        if (r+k, c) in point_set and (r, c+k) in point_set and (r+k, c+k) in point_set:
            part1 += 1
print(part1)

# P3 = (r1 + r2 + c2 - c1)//2, (c1 + c2 + r1 - r2)//2
# P4 = (r1 + r2 + c1 - c2)//2, (c1 + c2 + r2 - r1)//2
# As the coordinates must be integers, this modulo equation must hold:
#     r1 + r2 + c2 - c1 = 0 ( mod 2 )
# <=> r1 + r2 + c2 + c1 = 0 ( mod 2 )
# <=> r1 + c1 = r2 + c2 (mod 2)
# That means P1 and P2 must have the same "checkerboard color" (both even or both odd).
part2 = 0
for p1, p2 in combinations(points, 2):
    r1, c1 = p1
    r2, c2 = p2
    if (r1 + c1) % 2 != (r2 + c2) % 2:
        continue
    r3 = (r1 + r2 + c2 - c1) // 2
    c3 = (c1 + c2 + r1 - r2) // 2
    r4 = (r1 + r2 + c1 - c2) // 2
    c4 = (c1 + c2 + r2 - r1) // 2
    if (r3, c3) in point_set and (r4, c4) in point_set:
        part2 += 1
print(part2 // 2)
