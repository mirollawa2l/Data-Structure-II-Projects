import numpy as np
import random
import time
import matplotlib.pyplot as plt


# Function to generate a random NumPy array of size n
def generate_random_array(n):
    return np.random.randint(1, 10000, size=n)  # Generate random numbers from 1 to 10000


# Bubble Sort implementation
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # Swap
                swapped = True
        if not swapped:
            break


# Selection Sort implementation
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]  # Swap


# Insertion Sort implementation
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


# Quick Sort implementation
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]  # Choose pivot (middle element)
    left = arr[arr < pivot]  # Elements smaller than pivot
    middle = arr[arr == pivot]  # Elements equal to pivot
    right = arr[arr > pivot]  # Elements greater than pivot
    return np.concatenate((quick_sort(left), middle, quick_sort(right)))


# Max Heapify function
def max_heapify(arr, n, i):
    largest = i
    left = 2 * i + 1  # Left child
    right = 2 * i + 2  # Right child

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        max_heapify(arr, n, largest)


# Build Max Heap function
def build_max_heap(arr):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):  # Start from the last non-leaf node
        max_heapify(arr, n, i)


# Heap Sort implementation
def heap_sort(arr):
    n = len(arr)
    build_max_heap(arr)
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # Swap root (max) with the last element
        max_heapify(arr, i, 0)  # Heapify the reduced heap


# Partition function for Quick Sort
def partition(arr, low, high):
    pivot = arr[high]  # Choose the last element as pivot
    i = low - 1  # Index of smaller element

    for j in range(low, high):
        if arr[j] <= pivot:  # If current element is smaller than or equal to pivot
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # Swap

    arr[i + 1], arr[high] = arr[high], arr[i + 1]  # Swap pivot into correct position
    return i + 1


def randomized_partition(arr, low, high):
    pivot_index = random.randint(low, high)  # Pick a random pivot
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]  # Swap pivot with last element
    return partition(arr, low, high)  # Use the original partition logic


def quick_sort_recursive(arr, low, high):
    if low < high:
        pi = randomized_partition(arr, low, high)
        quick_sort_recursive(arr, low, pi - 1)
        quick_sort_recursive(arr, pi + 1, high)


def Merge(first,mid,last,arr):
    n1=mid-first+1
    n2=last-mid
    arr1 = [0] * n1
    arr2 = [0] * n2

    for i in range (n1):
        arr1[i]=arr[first+i]
    for j in range (n2):
        arr2[j]=arr[mid+1+j]

    i=0
    j=0
    index=first

    while i<n1 and j<n2 :
        if arr1[i]<=arr2[j]:
            arr[index]=arr1[i]
            i+=1
            index+=1

        elif arr2[j]<arr1[i]:
            arr[index] = arr2[j]
            j+=1
            index+=1
    while i<n1:
        arr[index] = arr1[i]
        i += 1
        index += 1
    while j< n2:
        arr[index] = arr2[j]
        j += 1
        index += 1
    print(arr)
    return arr

#merge sort implementation
def merge_sort (first,last,arr):
    if first>=last:
        return
    mid=(first+last)//2
    merge_sort(first,mid,arr)
    merge_sort(mid+1,last,arr)
    Merge(first,mid,last,arr)


# Function to test sorting algorithms
def test_sorting_algorithms(array_sizes):
    bubble_times, selection_times, insertion_times, heap_times, quick_times, merge_times = [], [], [], [], [] , []

    for size in array_sizes:
        arr = generate_random_array(size)

        arr_bubble = arr.copy()
        arr_selection = arr.copy()
        arr_insertion = arr.copy()
        arr_heap = arr.copy()
        arr_quick = arr.copy()
        arr_merge=arr.copy()

        # Bubble Sort
        start_time = time.time()
        bubble_sort(arr_bubble)
        end_time = time.time()
        bubble_times.append(1000 * (end_time - start_time))

        # Selection Sort
        start_time = time.time()
        selection_sort(arr_selection)
        end_time = time.time()
        selection_times.append(1000 * (end_time - start_time))

        # Insertion Sort
        start_time = time.time()
        insertion_sort(arr_insertion)
        end_time = time.time()
        insertion_times.append(1000 * (end_time - start_time))

        # Heap Sort
        start_time = time.time()
        heap_sort(arr_heap)
        end_time = time.time()
        heap_times.append(1000 * (end_time - start_time))

        # Quick Sort
        start_time = time.time()
        quick_sort_recursive(arr_quick, 0, len(arr_quick) - 1)
        end_time = time.time()
        quick_times.append(1000 * (end_time - start_time))

        # Merge Sort
        start_time = time.time()
        merge_sort(0,len(arr_merge)-1,arr_merge)
        end_time = time.time()
        merge_times.append(1000 * (end_time - start_time))

    return bubble_times, selection_times, insertion_times, heap_times, quick_times,merge_times


# Test sorting algorithms
array_sizes = np.array([1000, 10000, 25000, 50000, 75000, 100000])
bubble_times, selection_times, insertion_times, heap_times, quick_times,merge_times = test_sorting_algorithms(array_sizes)

# Plot results
plt.figure(figsize=(10, 6))
plt.plot(array_sizes, bubble_times, label="Bubble Sort", color='red', marker='o')
plt.plot(array_sizes, selection_times, label="Selection Sort", color='green', marker='')
plt.plot(array_sizes, insertion_times, label="Insertion Sort", color='blue', marker='^')
plt.plot(array_sizes, heap_times, label="Heap Sort", color='purple', marker='.')
plt.plot(array_sizes, quick_times, label="Quick Sort", color='black', marker='D')  # 'D' for diamond
plt.plot(array_sizes, quick_times, label="Merge Sort", color='orange', marker='s')

# Adding labels and title
plt.xlabel('Array Size')
plt.ylabel('Time (ms)')
plt.title('Time vs Array Size for Sorting Algorithms')

# Add a legend
plt.legend()
plt.grid(True)
plt.show()
