import random
import time
import matplotlib.pyplot as plt


# Function to generate a random array of size n
def generate_random_array(n):
    return [random.randint(1, 10000) for _ in range(n)]  #generate random number from 1 -> 10000


# Bubble Sort implementation
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j] #swap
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
        arr[i], arr[min_idx] = arr[min_idx], arr[i] #swap


# Insertion Sort implementation
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


# Function to test the sorting algorithms and record the execution times
def test_sorting_algorithms(array_sizes):
    bubble_times = []
    selection_times = []
    insertion_times = []

    for size in array_sizes:
        # Generate the random array for testing
        arr_bubble = generate_random_array(size)
        arr_selection = arr_bubble.copy()
        arr_insertion = arr_bubble.copy()

        # Test Bubble Sort
        start_time = time.time()
        bubble_sort(arr_bubble)
        end_time = time.time()
        bubble_times.append(1000 * (end_time - start_time))  # Convert to milliseconds
        print(f'Bubble sort at n= {size} is {1000 * (end_time - start_time)} ms')

        # Test Selection Sort
        start_time = time.time()
        selection_sort(arr_selection)
        end_time = time.time()
        selection_times.append(1000 * (end_time - start_time))  # Convert to milliseconds
        print(f'Selection Sort at n= {size} is {1000 * (end_time - start_time)} ms')


        # Test Insertion Sort
        start_time = time.time()
        insertion_sort(arr_insertion)
        end_time = time.time()
        insertion_times.append(1000 * (end_time - start_time))  # Convert to milliseconds
        print(f'Insertion sort at n= {size} is {1000 * (end_time - start_time)} ms')


    return bubble_times, selection_times, insertion_times


# Define the sizes of the arrays you want to test
array_sizes = [1000,10000,25000,50000,75000,100000]
# array_sizes = [100,500,1000]


# Get the sorting times for different array sizes
bubble_times, selection_times, insertion_times = test_sorting_algorithms(array_sizes)

# Plotting the graph
plt.figure(figsize=(10, 6))
plt.plot(array_sizes, bubble_times, label="Bubble Sort", color='red', marker='o')
plt.plot(array_sizes, selection_times, label="Selection Sort", color='green', marker='x')
plt.plot(array_sizes, insertion_times, label="Insertion Sort", color='blue', marker='^')

# Adding labels and title
plt.xlabel('Array Size')
plt.ylabel('Time (ms)')
plt.title('Time vs Array Size for Sorting Algorithms')

# Add a legend to the plot
plt.legend()

# Show the plot
plt.grid(True)
plt.show()

