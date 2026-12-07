from pathlib import Path
from itertools import combinations

inp = Path("day3.in").read_text().splitlines()

points: list[tuple[int, int]] = []
for r, _ in enumerate(inp):
    for c, _ in enumerate(inp[r]):
        if inp[r][c] == '#':
            points.append((r, c))
point_set = set(points)

part1 = 0
for p1, p2 in combinations(points, 2):
    r1, c1 = p1
    r2, c2 = p2
    if r1 == r2 or c1 == c2: # same coordinate axes
        continue
    if abs(r1 - r2) == abs(c1 - c2) and inp[r1][c2] == '#' and inp[r2][c1] == '#':
        part1 += 1
# double counting: as we are counting two points for a diagonal
# (P1,P2) and (P2,P1) are representing the same diagonal
print(part1 // 2)

# P3 = (r1 + r2 + c2 - c1)//2, (c1 + c2 + r1 - r2)//2
# P4 = (r1 + r2 + c1 - c2)//2, (c1 + c2 + r2 - r1)//2
# as the coordinates must be an integer, this modulo equation must be true
#     r1 + r2 + c2 - c1 = 0 ( mod 2 )
# <=> r1 + r2 + c2 + c1 = 0 ( mod 2 )
# <=> r1 + c1 = r2 + c2 (mod 2)
# that means P1 and P2 must have the same 'checkerboard color' (both even or both odd)
part2 = 0
for p1, p2 in combinations(points, 2):
    r1, c1 = p1
    r2, c2 = p2
    if (r1 + c1 + r2 + c2) % 2 != 0:
        continue
    r3 = (r1 + r2 + c2 - c1) // 2
    c3 = (c1 + c2 + r1 - r2) // 2
    r4 = (r1 + r2 + c1 - c2) // 2
    c4 = (c1 + c2 + r2 - r1) // 2
    if (r3, c3) in point_set and (r4, c4) in point_set:
        part2 += 1
print(part2 // 2)
