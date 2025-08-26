import sys
import bisect

class FenwickTree:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (self.n + 1)  # 1-based indexing
    
    def update(self, idx, delta=1):
        while idx <= self.n:
            self.tree[idx] += delta
            idx += idx & -idx
    
    def query(self, idx):
        res = 0
        while idx > 0:
            res += self.tree[idx]
            idx -= idx & -idx
        return res

def main():
    input = sys.stdin.read().split()
    ptr = 0
    t = int(input[ptr])
    ptr += 1
    for _ in range(t):
        n = int(input[ptr])
        ptr += 1
        q = list(map(int, input[ptr:ptr + n]))
        ptr += n
        p = list(map(int, input[ptr:ptr + n]))
        ptr += n
        # Pair each p_i with q_i and sort by p's x-coordinate
        pairs = list(zip(p, q))
        pairs.sort(key=lambda x: x[0])
        # Extract the q's x-coordinates in the sorted order
        A = [q for (p_x, q) in pairs]
        # Coordinate compression
        sorted_A = sorted(A)
        compressed = []
        for x in A:
            rank = bisect.bisect_left(sorted_A, x) + 1  # 1-based rank
            compressed.append(rank)
        # Count inversions using Fenwick Tree
        ft = FenwickTree(n)
        inversion_count = 0
        for x in reversed(compressed):
            inversion_count += ft.query(x - 1)
            ft.update(x)
        print(inversion_count)

if __name__ == "__main__":
    main()