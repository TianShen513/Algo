import sys

def merge(left, right):
    merged = []
    i = j = 0
    split_count = 0
    len_left = len(left)
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            split_count += len_left - i
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, split_count

def merge_sort(arr):
    if len(arr) <= 1:
        return arr, 0
    mid = len(arr) // 2
    left, left_count = merge_sort(arr[:mid])
    right, right_count = merge_sort(arr[mid:])
    merged, split_count = merge(left, right)
    return merged, left_count + right_count + split_count

def main():
    input = sys.stdin.read().split()
    ptr = 0
    k = int(input[ptr]) if input else 0
    ptr += 1
    for _ in range(k):
        if ptr >= len(input):
            j = 0
        else:
            j = int(input[ptr])
        ptr += 1
        arr = list(map(int, input[ptr:ptr+j])) if j > 0 else []
        ptr += j
        _, inv_count = merge_sort(arr)
        print(inv_count)

if __name__ == "__main__":
    main()