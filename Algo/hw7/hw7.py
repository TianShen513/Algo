def weighted_interval_scheduling(jobs):
    n = len(jobs)
    
    # If no jobs, return 0
    if n == 0:
        return 0
    
    # Sort jobs by end time
    jobs.sort(key=lambda x: x[1])
    
    # Find the latest non-overlapping job for each job
    latest_non_overlapping = [0] * n
    for i in range(1, n):
        # Binary search to find the latest job that doesn't overlap with the current job
        low, high = 0, i - 1
        while low <= high:
            mid = (low + high) // 2
            if jobs[mid][1] <= jobs[i][0]:  # If the end time of mid is <= start time of i
                low = mid + 1
            else:
                high = mid - 1
        latest_non_overlapping[i] = high
    
    # Dynamic programming to find the maximum weight
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        # Either take the current job and combine with the latest non-overlapping job,
        # or skip the current job and take the previous best
        weight_with_current = jobs[i-1][2] + dp[latest_non_overlapping[i-1] + 1]
        weight_without_current = dp[i-1]
        dp[i] = max(weight_with_current, weight_without_current)
    
    return dp[n]

def main():
    num_instances = int(input())
    results = []
    
    for _ in range(num_instances):
        num_jobs = int(input())
        jobs = []
        
        for _ in range(num_jobs):
            i, j, k = map(int, input().split())
            jobs.append((i, j, k))  # (start_time, end_time, weight)
        
        max_weight = weighted_interval_scheduling(jobs)
        results.append(max_weight)
    
    for result in results:
        print(result)

if __name__ == "__main__":
    main()