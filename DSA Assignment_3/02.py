# 2. Write a program to accept array elements from user and write a quick sort .function to sort the array elements
# also mention the total no. of partitions and total no.of swaps  
partitions = 0
swaps = 0

def quick_sort(arr):
    global partitions, swaps
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = []
    right = []

    partitions += 1

    for i in range(len(arr) - 1):

        if arr[i] <= pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])

    return quick_sort(left) + [pivot] + quick_sort(right)

n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    value = int(input("Enter element: "))
    arr.append(value)

result = quick_sort(arr)

print("Sorted Array:", result)
print("Total Partitions:", partitions)
print("Total Swaps:", swaps)
