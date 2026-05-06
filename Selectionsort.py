def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# 🔹 Taking input from user
user_input = input("Enter numbers separated by space: ")
arr = list(map(int, user_input.strip().split()))

# 🔹 Sorting
sorted_arr = selection_sort(arr)

print("Sorted array:", sorted_arr)