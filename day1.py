#!/run/current-system/sw/bin/python3

from pathlib import Path
from collections import Counter

numbers = [int(line) for line in Path("day1.in").read_text().split()]
ranked = Counter(numbers).most_common()
most_3 = ranked[:3]
least_3 = ranked[-3:]

part1 = 1
for item, c in most_3:
    part1 = part1 * int(item)
part2 = 1
for item, c in least_3:
    part2 = part2 * int(item)

print(part1)
print(part2)
