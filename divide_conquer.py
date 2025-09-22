import random
import time

#Merge Sort algorithm implementation
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # Split
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Conquer
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    # Merge the sorted arrays
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Append remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

# Quick Sort algorithm implementation
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # Randomized pivot selection
    pivot = arr[random.randint(0, len(arr)-1)]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    # Recursive call
    return quick_sort(left) + middle + quick_sort(right)

# benchmark function
def benchmark_sorting_algorithms():
    sizes = [1000, 2000, 4000]
    data_types = ['sorted', 'reverse', 'random']
    
    print(f"{'n':<6}{'Data Type':<10}{'Merge Sort Time(s)':<20}{'Quick Sort Time(s)':<20}")
    
    for n in sizes:
        for dtype in data_types:
            if dtype == 'sorted':
                arr = list(range(n))
            elif dtype == 'reverse':
                arr = list(range(n, 0, -1))
            else:
                arr = [random.randint(0, n) for _ in range(n)]
            
            # Merge Sort timing
            start = time.time()
            merge_sort(arr)
            merge_time = time.time() - start
            
            # Quick Sort timing
            start = time.time()
            quick_sort(arr)
            quick_time = time.time() - start
            
            print(f"{n:<6}{dtype:<10}{merge_time:<20.6f}{quick_time:<20.6f}")

# Run Benchmark dataset
if __name__ == "__main__":
    benchmark_sorting_algorithms()