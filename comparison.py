"""
    Week 4 Assignment
    Sachin Karki
    Satish Penmatsa
    2025 Fall - Algorithms and Data Structures (MSCS-532-M80) - Full Term
    University of the Cumberland – Kentucky
"""

import time
import random


def heapify(a, n, i):
    largest = i
    l, r = 2*i + 1, 2*i + 2
    if l < n and a[l] > a[largest]:
        largest = l
    if r < n and a[r] > a[largest]:
        largest = r
    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)

def heapsort(a):
    n = len(a)
    for i in range(n//2 - 1, -1, -1):
        heapify(a, n, i)
    for i in range(n-1, 0, -1):
        a[i], a[0] = a[0], a[i]
        heapify(a, i, 0)
    return a

def quicksort(a):
    if len(a) <= 1:
        return a
    pivot = a[len(a)//2]
    left  = [x for x in a if x < pivot]
    mid   = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]
    return quicksort(left) + mid + quicksort(right)

def mergesort(a):
    if len(a) <= 1:
        return a
    mid = len(a)//2
    left = mergesort(a[:mid])
    right = mergesort(a[mid:])
    i = j = 0
    result = []
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result

def time_sort(fn, arr):
    start = time.time()
    fn(arr[:])
    end = time.time()
    return end - start

sizes = [5000, 10000]
for n in sizes:
    arr = [random.randint(0, 10000) for _ in range(n)]
    print(f"\nInput size = {n}")
    print("Heapsort:", time_sort(heapsort, arr))
    print("Quicksort:", time_sort(quicksort, arr))
    print("Mergesort:", time_sort(mergesort, arr))
