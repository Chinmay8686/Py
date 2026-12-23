# 01 1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11] .
#also mention the total no. of partitions and total no.of comparisions 
def merge_sort(arr):
    global comparisons, partitions
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = arr[:mid]
    right = arr[mid:]

    partitions += 1

    left = merge_sort(left)
    right = merge_sort(right)

    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        comparisons += 1

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

arr = [28, 17, 44, 5, 10, 81, 11]
comparisons = 0
partitions = 0
result = merge_sort(arr)
print("Sorted Array:", result)
print("Total Partitions:", partitions)
print("Total Comparisons:", comparisons)
