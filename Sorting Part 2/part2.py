import random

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

def insertion_sort(arr,first,last):
    for i in range(first+1,last+1):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key



def hybrid_merge_insertion_sort (first,last,A ,treshold):
  if last-first+1 <= treshold :
    insertion_sort(A,first,last)
  elif first< last :
    mid=(first+last)//2
    hybrid_merge_insertion_sort(first,mid,A,treshold)
    hybrid_merge_insertion_sort(mid+1,last,A,treshold)
    Merge(first,mid,last,A)

# Test hyrid_merge_insertion
def test():
    i = 0
    arr = []
    n = 5
    while i < n:
        arr.append(random.randint(1, 100))
        i += 1

    k = 3  # Find the 3rd smallest element
    threshold = 6
    print("Original Array:", arr)
    print(f"The {k}th smallest element is {kth_smallest(arr, 0, len(arr) - 1, k - 1)}")
    hybrid_merge_insertion_sort(0, len(arr) - 1, arr, threshold)
    print("Sorted Array:", arr)


# Partition Function (Similar to Quick Sort Partition)
def partition(arr, low, high):
    pivot = arr[high]  # Choose the last element as pivot
    i = low - 1  # Index of smaller element

    for j in range(low, high):
        if arr[j] <= pivot:  # If current element is smaller than or equal to pivot
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # Swap

    arr[i + 1], arr[high] = arr[high], arr[i + 1]  # Swap pivot into correct position
    return i + 1


# Kth Smallest Element Function
def kth_smallest(arr, low, high, k):
    if low <= high:
        pi = partition(arr, low, high)

        if pi == k:
            return arr[pi]  # If partition index is the same as k, return the element
        elif pi > k:
            return kth_smallest(arr, low, pi - 1, k)  # Search in the left partition
        else:
            return kth_smallest(arr, pi + 1, high, k)  # Search in the right partition

test()

