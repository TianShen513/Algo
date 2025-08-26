import bisect
from collections import defaultdict
import sys

def main():
    input = sys.stdin.read().split()
    ptr = 0
    t = int(input[ptr])
    ptr += 1
    for _ in range(t):
        k = int(input[ptr])
        ptr += 1
        n = int(input[ptr])
        ptr += 1
        pages = list(map(int, input[ptr:ptr+n]))
        ptr += n
        
        # Preprocess occurrences and last_occurrence for each page
        occurrences = defaultdict(list)
        last_occurrence = {}
        for idx, page in enumerate(pages):
            occurrences[page].append(idx)
            last_occurrence[page] = idx
        
        cache = set()
        page_faults = 0
        
        for i in range(n):
            current = pages[i]
            if current in cache:
                continue
            page_faults += 1
            if len(cache) < k:
                cache.add(current)
            else:
                # Find the page to evict
                evict_page = None
                furthest = -1
                found_no_future = False
                # Check each page in the cache
                for p in cache:
                    if last_occurrence[p] <= i:
                        evict_page = p
                        found_no_future = True
                        break
                    lst = occurrences[p]
                    pos = bisect.bisect_right(lst, i)
                    if pos >= len(lst):
                        next_use = float('inf')
                    else:
                        next_use = lst[pos]
                    if next_use > furthest:
                        furthest = next_use
                        evict_page = p
                # Evict the chosen page
                cache.remove(evict_page)
                cache.add(current)
        print(page_faults)

if __name__ == "__main__":
    main()