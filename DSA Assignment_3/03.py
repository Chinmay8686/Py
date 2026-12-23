#03. Write a program to accept array elements from user and perform following
#operations
#a. Create Bubble_Sort Function to sort given array
#b. Create Binary_Search Function to search any elements in the data set

def bubble_sort(arr):
    n = len(arr)
    itr = 0 #for cnt iterrations happening in sorting 
    for i in range(n):
        # last i elements are sorted alredyy
        for j in range(0, n - i - 1):
            itr += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # switch position
    return arr, itr # using bubble sort

def binary_search(arr, target):

    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid  # target found
        elif arr[mid] < target:
            low = mid + 1  # search right half
        else:
            high = mid - 1  # search left half
    return -1  # target not in list

nums = list(map(int, input("Enter elements(spaces): ").split()))
sorted_nums, sort_itr = bubble_sort(nums)
print("Sorted Array:", sorted_nums)
print("Total no of bubble sort iterations:", sort_itr)

target = int(input("Enter element to search: "))
index = binary_search(sorted_nums, target)

if index != -1:
    print(f"Element found at index {index}")
else:
    print("Element not found")