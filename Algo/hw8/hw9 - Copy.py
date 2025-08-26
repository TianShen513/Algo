def main():
    import sys
    input = sys.stdin.read().split()
    ptr = 0
    T = int(input[ptr])
    ptr += 1
    for _ in range(T):
        n = int(input[ptr])
        W = int(input[ptr+1])
        ptr += 2
        sum_zero = 0
        items = []
        for __ in range(n):
            w = int(input[ptr])
            v = int(input[ptr+1])
            ptr += 2
            if w == 0:
                sum_zero += v
            else:
                items.append((w, v))
        dp = [0] * (W + 1)
        for w, v in items:
            for j in range(W, w - 1, -1):
                if dp[j - w] + v > dp[j]:
                    dp[j] = dp[j - w] + v
        print(sum_zero + dp[W])

if __name__ == "__main__":
    main()