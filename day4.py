from pathlib import Path

barcodes = Path(__file__).with_name('day4.in').read_text().splitlines()

# Complexity: O(L^2), where L is the barcode's length
def min_instructions(barcode: str) -> int:
    n = len(barcode)
    # Try to split the barcode into a repeating pattern of k colors
    for k in range(1, n + 1):
        # For each offset in [0, k-1], check that all positions offset, offset + k,
        # offset + 2k, ... have the same color ('?' matches any color)
        valid = True
        for offset in range(k):
            known = {barcode[i] for i in range(offset, n, k) if barcode[i] != '?'}
            if len(known) > 1:
                valid = False
                break # a pattern of k colors cannot satisfy this barcode
        # print(f'{line}: k={k} offset={offset} known={known} valid={valid}')
        if valid is True:
            return k
    raise AssertionError("Unreachable: k = n is always valid, so this indicates an algorithm error.")

print(sum([min_instructions(b) for b in barcodes]))

# Part 2
long_barcode = "".join(barcodes)
print(min_instructions(long_barcode))