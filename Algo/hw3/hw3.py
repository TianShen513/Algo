def solve():
    import sys

    data = sys.stdin.read().strip().split()
    # data now holds all tokens from stdin in a list: [k, n, i, j, i, j, ...]

    # First integer is k, the number of instances
    k = int(data[0])
    index = 1  # To keep track of our position in data

    for _ in range(k):
        # Read n, the number of jobs in this instance
        n = int(data[index])
        index += 1

        # Read the n intervals
        intervals = []
        for __ in range(n):
            start_time = int(data[index])
            end_time   = int(data[index+1])
            index += 2
            intervals.append((start_time, end_time))
        
        # Sort intervals by their end time (the second element)
        intervals.sort(key=lambda x: x[1])

        # Greedy selection of non-overlapping intervals
        count = 0
        current_end = -1  # Track the end time of the last chosen interval
        for (s, e) in intervals:
            if s >= current_end: 
                # We can schedule this job
                count += 1
                current_end = e
        
        # Output the result for this test instance
        print(count)

# If you want to run this directly (instead of an online judge), uncomment:
if __name__ == "__main__":
    solve()
