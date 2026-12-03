#!/run/current-system/sw/bin/python3

from pathlib import Path
from collections import Counter

COLORS = "roygbv"
POS = {c: i for i, c in enumerate(COLORS)}
N = len(COLORS)

def distance(stops: str) -> int:
    total = 0
    prev = 'r' # initial robot position at r
    for cur in stops:
        total += (POS[cur] - POS[prev]) % N or N # modulo (%) handle negatives, "or X" handle zero
        prev = cur
    return total

program = Path("day2.in").read_text().strip()
print(distance(program))

"""Part 2: reorder the moves to make the total distance as long as possible.
A moves is at most 6 steps, and only a move to the same color is 6 (a full lap).
A moves to a different color is at most 5, which is one step backward on the ring.
So group the moves by color that walks backward: r, v, b, g, y, o
- Every r move is 6, because robot starts at r.
- In each later group, the first move is 5 and the rest are 6.
  If a color is missing, the jump over it is shorter.
"""
BACKWARD_COLORS = "rvbgyo"
print(distance("".join(sorted(program, key=BACKWARD_COLORS.index))))